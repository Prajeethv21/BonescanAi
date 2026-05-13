import os
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader, WeightedRandomSampler
from sklearn.metrics import confusion_matrix, classification_report
from collections import Counter

DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
BATCH_SIZE = 16  # Larger batch = faster training
EPOCHS = 20  # Balanced: enough to learn, not too slow
NUM_WORKERS = 0  
LR = 1e-4  # Good learning rate for transfer learning
WEIGHT_DECAY = 1e-5  # Light regularization
MODEL_SAVE_PATH = r"C:\Users\praje\Documents\Majorproject\project_codes\densenet_best.pt"
CONFIDENCE_THRESHOLD = 0.75  # Minimum confidence to accept prediction

# Early stopping parameters
PATIENCE = 5  # Stop if no improvement for 5 epochs
MIN_DELTA = 0.005  # Minimum improvement to be considered

print("Using device:", DEVICE)

# Efficient data augmentation
transform_train = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(10),
    transforms.ColorJitter(brightness=0.1, contrast=0.1),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])  # ImageNet stats
])

transform_val = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

train_dir = os.path.join(DATA_ROOT, "train")
val_dir   = os.path.join(DATA_ROOT, "val")

if not os.path.isdir(train_dir):
    raise SystemExit(f"Train dir not found: {train_dir}")
if not os.path.isdir(val_dir):
    raise SystemExit(f"Val dir not found: {val_dir}")

train_ds = datasets.ImageFolder(train_dir, transform=transform_train)
val_ds   = datasets.ImageFolder(val_dir, transform=transform_val)

print("Classes:", train_ds.classes)
NUM_CLASSES = len(train_ds.classes)
if NUM_CLASSES < 2:
    raise SystemExit("Error: less than 2 classes detected. Check prepared_dataset folder structure!")

# Calculate class distribution
class_counts = Counter([label for _, label in train_ds.samples])
total_samples = len(train_ds)

train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True, num_workers=NUM_WORKERS)
val_loader   = DataLoader(val_ds, batch_size=BATCH_SIZE, shuffle=False, num_workers=NUM_WORKERS)

print(f"\nDataset Statistics:")
print(f"Total training samples: {len(train_ds)}")
print(f"Total validation samples: {len(val_ds)}")
print(f"Class distribution:")
for cls_idx, cls_name in enumerate(train_ds.classes):
    count = class_counts[cls_idx]
    percentage = (count / total_samples) * 100
    print(f"  {cls_name}: {count} samples ({percentage:.1f}%)")

densenet = models.densenet121(pretrained=True)  # uses ImageNet weights

in_features = densenet.classifier.in_features
densenet.classifier = nn.Sequential(
    nn.Dropout(0.4),
    nn.Linear(in_features, NUM_CLASSES)
)
model = densenet.to(DEVICE)

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)

scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
    optimizer,
    mode='max',  
    factor=0.5,
    patience=3,
    min_lr=1e-7
)

def evaluate(return_confidence=False):
    """Enhanced evaluation with confidence scores"""
    model.eval()
    total = 0
    correct = 0
    high_confidence_correct = 0
    high_confidence_total = 0
    preds_list = []
    labels_list = []
    confidence_list = []
    running_loss = 0.0

    with torch.no_grad():
        for imgs, labels in val_loader:
            imgs, labels = imgs.to(DEVICE), labels.to(DEVICE)
            outputs = model(imgs)
            loss = criterion(outputs, labels)
            running_loss += loss.item() * imgs.size(0)

            # Get probabilities and confidence
            probs = F.softmax(outputs, dim=1)
            confidences, preds = torch.max(probs, dim=1)
            
            correct += (preds == labels).sum().item()
            total += labels.size(0)

            # Track high-confidence predictions
            high_conf_mask = confidences >= CONFIDENCE_THRESHOLD
            high_confidence_correct += ((preds == labels) & high_conf_mask).sum().item()
            high_confidence_total += high_conf_mask.sum().item()

            preds_list.extend(preds.cpu().numpy().tolist())
            labels_list.extend(labels.cpu().numpy().tolist())
            confidence_list.extend(confidences.cpu().numpy().tolist())

    avg_loss = running_loss / total if total > 0 else 0
    acc = 100 * correct / total if total > 0 else 0
    high_conf_acc = 100 * high_confidence_correct / high_confidence_total if high_confidence_total > 0 else 0
    avg_confidence = np.mean(confidence_list)
    
    if return_confidence:
        return avg_loss, acc, high_conf_acc, avg_confidence, np.array(preds_list), np.array(labels_list), np.array(confidence_list)
    return avg_loss, acc, np.array(preds_list), np.array(labels_list)

best_val_acc = 0.0
epochs_without_improvement = 0
training_history = {'train_loss': [], 'train_acc': [], 'val_loss': [], 'val_acc': []}

print(f"\n{'='*60}")
print(f"Starting Training: {EPOCHS} epochs (patience={PATIENCE})")
print(f"{'='*60}\n")

for epoch in range(EPOCHS):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0

    for batch_idx, (imgs, labels) in enumerate(train_loader):
        imgs, labels = imgs.to(DEVICE), labels.to(DEVICE)

        optimizer.zero_grad()
        outputs = model(imgs)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item() * imgs.size(0)
        preds = outputs.argmax(dim=1)
        correct += (preds == labels).sum().item()
        total += labels.size(0)
        
        # Print progress every 20 batches
        if (batch_idx + 1) % 20 == 0:
            batch_acc = 100 * correct / total
            print(f"  Batch [{batch_idx+1}/{len(train_loader)}] - Loss: {loss.item():.4f}, Acc: {batch_acc:.2f}%", end='\r')

    train_loss = running_loss / total if total > 0 else 0
    train_acc = 100 * correct / total if total > 0 else 0
    
    val_loss, val_acc, val_high_conf_acc, avg_conf, _, _, _ = evaluate(return_confidence=True)
    
    # Store history
    training_history['train_loss'].append(train_loss)
    training_history['train_acc'].append(train_acc)
    training_history['val_loss'].append(val_loss)
    training_history['val_acc'].append(val_acc)
    
    scheduler.step(val_acc)
    
    print(f"\n{'='*80}")
    print(f"Epoch {epoch+1}/{EPOCHS}")
    print(f"  Train: Loss={train_loss:.4f}, Acc={train_acc:.2f}%")
    print(f"  Val:   Loss={val_loss:.4f}, Acc={val_acc:.2f}%, High-Conf Acc={val_high_conf_acc:.2f}%")
    print(f"  Avg Confidence: {avg_conf:.4f}")
    print(f"  Current LR: {optimizer.param_groups[0]['lr']:.2e}")

    # Check for improvement
    if val_acc > best_val_acc + MIN_DELTA:
        improvement = val_acc - best_val_acc
        best_val_acc = val_acc
        epochs_without_improvement = 0
        torch.save({
            'epoch': epoch + 1,
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict(),
            'val_acc': val_acc,
            'train_acc': train_acc,
            'classes': train_ds.classes,
            'confidence_threshold': CONFIDENCE_THRESHOLD
        }, MODEL_SAVE_PATH)
        print(f"  ✅ NEW BEST! Saved model (improved by {improvement:.2f}%)")
    else:
        epochs_without_improvement += 1
        print(f"  ⏸️  No improvement ({epochs_without_improvement}/{PATIENCE})")
        
        if epochs_without_improvement >= PATIENCE:
            print(f"\n🛑 Early stopping triggered after {epoch+1} epochs")
            break
    
    print(f"{'='*80}\n")

print("\n" + "="*80)
print("FINAL EVALUATION - Loading Best Model")
print("="*80)

checkpoint = torch.load(MODEL_SAVE_PATH, map_location=DEVICE)
model.load_state_dict(checkpoint['model_state_dict'])
val_loss, val_acc, high_conf_acc, avg_conf, preds, labels, confidences = evaluate(return_confidence=True)

print(f"\nBest Model Performance:")
print(f"  Overall Validation Accuracy: {val_acc:.2f}%")
print(f"  High-Confidence Accuracy (conf >= {CONFIDENCE_THRESHOLD}): {high_conf_acc:.2f}%")
print(f"  Average Confidence: {avg_conf:.4f}")
print(f"  Training Epoch: {checkpoint['epoch']}")

# Confidence distribution
low_conf_count = np.sum(confidences < CONFIDENCE_THRESHOLD)
low_conf_percentage = (low_conf_count / len(confidences)) * 100
print(f"\nConfidence Analysis:")
print(f"  Low confidence predictions (<{CONFIDENCE_THRESHOLD}): {low_conf_count} ({low_conf_percentage:.1f}%)")
print(f"  These cases should be referred to doctors for manual diagnosis")

print("\nConfusion Matrix:")
cm = confusion_matrix(labels, preds)
print(cm)

print("\nDetailed Classification Report:")
report = classification_report(labels, preds, target_names=train_ds.classes, digits=4, zero_division=0)
print(report)

# Per-class confidence analysis
print("\nPer-Class Confidence Analysis:")
for cls_idx, cls_name in enumerate(train_ds.classes):
    cls_mask = labels == cls_idx
    if np.sum(cls_mask) > 0:
        cls_confidences = confidences[cls_mask]
        cls_correct = (preds[cls_mask] == labels[cls_mask])
        cls_acc = 100 * np.sum(cls_correct) / np.sum(cls_mask)
        avg_cls_conf = np.mean(cls_confidences)
        print(f"  {cls_name}:")
        print(f"    Accuracy: {cls_acc:.2f}%")
        print(f"    Avg Confidence: {avg_cls_conf:.4f}")
        print(f"    Min Confidence: {np.min(cls_confidences):.4f}")

print("\n" + "="*80)
print("TRAINING COMPLETE!")
print("="*80)
print(f"\n⚠️  IMPORTANT: For predictions with confidence < {CONFIDENCE_THRESHOLD},")
print("    the system should recommend consulting a specialist for manual diagnosis.")
print("\n📊 Model saved to:", MODEL_SAVE_PATH)
print("="*80)
