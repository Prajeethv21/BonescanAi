/**
 * Location-Based Hospital Finder
 * 
 * Purpose: After medical image analysis on the dashboard, automatically detects
 * user's GPS location and displays nearby hospitals sorted by distance.
 * 
 * Features:
 * - Automatic geolocation detection (with Delhi fallback)
 * - Distance calculation using Haversine formula
 * - Display of 5 nearest hospitals with details
 * - Integration with existing appointment booking system (/appointments)
 * 
 * Integration: Works with LocationBasedHospitalFinder utility and existing
 * AppointmentScheduler for seamless booking flow.
 */

(function() {
  'use strict';

  let userLocation = null;

  // Show location prompt modal
  function showLocationPrompt() {
    return new Promise((resolve) => {
      // Create modal
      const modal = document.createElement('div');
      modal.id = 'locationModal';
      modal.innerHTML = `
        <div id="locationModalBackdrop" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.7); z-index: 10000; display: flex; align-items: center; justify-content: center; backdrop-filter: blur(5px);">
          <div id="locationModalContent" style="background: linear-gradient(135deg, #0a1628 0%, #112442 100%); border: 2px solid rgba(77, 124, 255, 0.5); border-radius: 20px; padding: 2.5rem; max-width: 550px; width: 90%; box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5); position: relative;">
            <button id="closeLocationModal" style="position: absolute; top: 1rem; right: 1rem; background: rgba(255, 77, 77, 0.2); color: #ff6b6b; border: 1px solid rgba(255, 77, 77, 0.5); border-radius: 50%; width: 35px; height: 35px; font-size: 1.3rem; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: all 0.3s; line-height: 1;" onmouseover="this.style.background='rgba(255, 77, 77, 0.4)'; this.style.transform='scale(1.1)'" onmouseout="this.style.background='rgba(255, 77, 77, 0.2)'; this.style.transform='scale(1)'" title="Close">✕</button>
            <div style="text-align: center; margin-bottom: 2rem;">
              <div style="font-size: 3.5rem; margin-bottom: 1rem;">📍</div>
              <h2 style="color: #7ba3ff; font-size: 1.8rem; margin-bottom: 0.5rem; font-family: 'Orbitron', sans-serif;">Find Nearby Hospitals</h2>
              <p style="color: rgba(232, 240, 255, 0.8); font-size: 1rem;">We need your location to recommend the nearest specialized hospitals for treatment</p>
            </div>
            
            <div style="display: flex; gap: 1rem; flex-direction: column;">
              <button id="autoLocationBtn" style="padding: 1rem 2rem; background: linear-gradient(135deg, #4d7cff 0%, #3a5fd9 100%); color: white; border: none; border-radius: 12px; font-size: 1rem; font-weight: 600; cursor: pointer; transition: all 0.3s; box-shadow: 0 4px 15px rgba(77, 124, 255, 0.3);">
                📡 Detect My Location Automatically (GPS)
              </button>
              
              <button id="ipLocationBtn" style="padding: 1rem 2rem; background: linear-gradient(135deg, #28a745 0%, #218838 100%); color: white; border: none; border-radius: 12px; font-size: 1rem; font-weight: 600; cursor: pointer; transition: all 0.3s; box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);">
                🌐 Use My City (Based on IP)
              </button>
              
              <div style="position: relative;">
                <div style="position: absolute; left: 0; right: 0; top: 50%; border-top: 1px solid rgba(77, 124, 255, 0.3);"></div>
                <div style="position: relative; text-align: center;">
                  <span style="background: linear-gradient(135deg, #0a1628 0%, #112442 100%); padding: 0 1rem; color: rgba(232, 240, 255, 0.6); font-size: 0.9rem;">or select</span>
                </div>
              </div>
              
              <select id="citySelect" style="padding: 1rem; background: rgba(77, 124, 255, 0.1); color: #7ba3ff; border: 1px solid rgba(77, 124, 255, 0.3); border-radius: 12px; font-size: 1rem; font-weight: 600; cursor: pointer;">
                <option value="">🏙️ Select Your City</option>
                <option value="12.9716,77.5946">Bangalore</option>
                <option value="19.0760,72.8777">Mumbai</option>
                <option value="28.6139,77.2090">Delhi/NCR</option>
                <option value="13.0827,80.2707">Chennai</option>
                <option value="22.5726,88.3639">Kolkata</option>
                <option value="17.3850,78.4867">Hyderabad</option>
                <option value="18.5204,73.8567">Pune</option>
                <option value="23.0225,72.5714">Ahmedabad</option>
              </select>
            </div>
            
            <div id="locationStatus" style="margin-top: 1.5rem; padding: 1rem; background: rgba(77, 124, 255, 0.1); border-radius: 10px; display: none;">
              <p style="color: #7ba3ff; text-align: center; margin: 0; font-size: 0.95rem;"></p>
            </div>
            
            <div id="detectedLocation" style="margin-top: 1rem; padding: 0.75rem; background: rgba(40, 167, 69, 0.1); border-radius: 8px; display: none; border: 1px solid rgba(40, 167, 69, 0.3);">
              <p style="color: #28a745; text-align: center; margin: 0; font-size: 0.85rem;"></p>
            </div>
          </div>
        </div>
      `;
      
      document.body.appendChild(modal);
      
      const autoBtn = document.getElementById('autoLocationBtn');
      const ipBtn = document.getElementById('ipLocationBtn');
      const citySelect = document.getElementById('citySelect');
      const statusDiv = document.getElementById('locationStatus');
      const detectedDiv = document.getElementById('detectedLocation');
      const closeBtn = document.getElementById('closeLocationModal');
      const backdrop = document.getElementById('locationModalBackdrop');
      const modalContent = document.getElementById('locationModalContent');
      
      // Close button functionality
      closeBtn.addEventListener('click', () => {
        modal.remove();
        resolve(null); // Return null if user closes without selecting
      });
      
      // Close when clicking outside the modal
      backdrop.addEventListener('click', (e) => {
        if (e.target === backdrop) {
          modal.remove();
          resolve(null);
        }
      });
      
      // Auto detect location via GPS
      autoBtn.addEventListener('click', () => {
        statusDiv.style.display = 'block';
        statusDiv.querySelector('p').textContent = '🔍 Detecting your GPS location...';
        
        if (!navigator.geolocation) {
          statusDiv.querySelector('p').textContent = '❌ Geolocation not supported. Please select your city manually.';
          return;
        }
        
        navigator.geolocation.getCurrentPosition(
          (position) => {
            userLocation = {
              latitude: position.coords.latitude,
              longitude: position.coords.longitude
            };
            detectedDiv.style.display = 'block';
            detectedDiv.querySelector('p').textContent = `✅ Location detected: ${userLocation.latitude.toFixed(4)}, ${userLocation.longitude.toFixed(4)}`;
            statusDiv.querySelector('p').textContent = '✅ Finding nearby hospitals...';
            setTimeout(() => {
              modal.remove();
              resolve(userLocation);
            }, 1000);
          },
          (error) => {
            console.warn('Geolocation error:', error.message);
            statusDiv.querySelector('p').textContent = '⚠️ GPS access denied. Please use IP location or select your city manually.';
          }
        );
      });
      
      // Use IP-based location
      ipBtn.addEventListener('click', async () => {
        statusDiv.style.display = 'block';
        statusDiv.querySelector('p').textContent = '🌐 Detecting your city via IP...';
        
        try {
          const response = await fetch('https://ipapi.co/json/');
          const data = await response.json();
          
          userLocation = {
            latitude: data.latitude,
            longitude: data.longitude
          };
          
          detectedDiv.style.display = 'block';
          detectedDiv.querySelector('p').textContent = `✅ Detected: ${data.city}, ${data.region} (${data.latitude.toFixed(4)}, ${data.longitude.toFixed(4)})`;
          statusDiv.querySelector('p').textContent = '✅ Finding nearby hospitals...';
          
          setTimeout(() => {
            modal.remove();
            resolve(userLocation);
          }, 1000);
        } catch (error) {
          console.error('IP geolocation error:', error);
          statusDiv.querySelector('p').textContent = '⚠️ IP location failed. Please select your city manually.';
        }
      });
      
      // Manual city selection
      citySelect.addEventListener('change', (e) => {
        if (e.target.value) {
          const [lat, lon] = e.target.value.split(',').map(parseFloat);
          userLocation = {
            latitude: lat,
            longitude: lon
          };
          
          detectedDiv.style.display = 'block';
          detectedDiv.querySelector('p').textContent = `✅ Selected: ${citySelect.options[citySelect.selectedIndex].text}`;
          statusDiv.style.display = 'block';
          statusDiv.querySelector('p').textContent = '✅ Finding nearby hospitals...';
          
          setTimeout(() => {
            modal.remove();
            resolve(userLocation);
          }, 1000);
        }
      });
    });
  }

  // Get user's geolocation (with prompt)
  function getUserLocation() {
    return showLocationPrompt();
  }

  // Find nearby hospitals
  async function findNearbyHospitals(maxResults = 5) {
    try {
      const location = await getUserLocation();
      
      const response = await fetch('/api/find_nearby_hospitals', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          latitude: location.latitude,
          longitude: location.longitude,
          max_results: maxResults
        })
      });

      const result = await response.json();
      
      if (result.success) {
        return result.hospitals;
      } else {
        throw new Error(result.message);
      }
    } catch (error) {
      console.error('Error finding hospitals:', error);
      return [];
    }
  }

  // Display hospitals in UI
  function displayHospitals(hospitals, containerId = 'hospitalsContainer') {
    const container = document.getElementById(containerId);
    
    if (!container) {
      console.warn('Hospital container not found');
      return;
    }

    if (hospitals.length === 0) {
      container.innerHTML = `
        <div style="text-align: center; padding: 2rem; color: var(--text-gray);">
          <p>No hospitals found in your area</p>
        </div>
      `;
      return;
    }

    container.innerHTML = hospitals.map(hospital => `
      <div class="hospital-card cursor-target">
        <div class="hospital-icon">${hospital.icon}</div>
        <h3 class="hospital-name">${hospital.name}</h3>
        <p class="hospital-location">📍 ${hospital.location}</p>
        <p class="hospital-distance">📏 ${hospital.distance_km.toFixed(1)} km away</p>
        <div class="hospital-rating">⭐ ${hospital.rating}/5.0</div>
        <p class="hospital-description">${hospital.description}</p>
        <div class="hospital-specialties">
          ${hospital.specialties.slice(0, 3).map(s => `<span class="specialty-tag">${s}</span>`).join('')}
        </div>
        <div class="hospital-info" style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(77, 124, 255, 0.2);">
          <p style="color: var(--text-gray); font-size: 0.9rem;">
            👨‍⚕️ ${hospital.doctors ? hospital.doctors.length : 0} specialist doctors available
          </p>
          <p style="color: var(--text-gray); font-size: 0.9rem; margin-top: 0.5rem;">
            📞 ${hospital.contact.phone}
          </p>
        </div>
        <button onclick="window.location.href='/appointments'" class="hospital-book-btn cursor-target" style="width: 100%; margin-top: 1rem; padding: 0.75rem; background: linear-gradient(135deg, #4d7cff 0%, #3a5fd9 100%); color: white; border: none; border-radius: 10px; font-weight: 600; cursor: pointer; transition: all 0.3s;">
          Book Appointment
        </button>
      </div>
    `).join('');
  }

  // Initialize when analysis is complete
  function initializeAfterAnalysis() {
    // Check if we're on dashboard with results
    const reportSection = document.querySelector('.report-section');
    const mainContent = document.querySelector('.main-content');
    
    if (!reportSection || !mainContent) {
      return;
    }

    // Check if hospitals section already exists
    if (document.querySelector('.nearby-hospitals-section')) {
      return;
    }

    // Create hospitals section
    const hospitalsSection = document.createElement('section');
    hospitalsSection.className = 'section nearby-hospitals-section';
    hospitalsSection.innerHTML = `
      <div class="section-header">
        <h2 class="section-title">🏥 Recommended Hospitals Near You</h2>
        <p class="section-subtitle">Based on your current location and diagnosis</p>
      </div>
      <div id="hospitalsContainer" class="hospitals-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-bottom: 2rem;">
        <div style="text-align: center; padding: 2rem; color: var(--text-gray);">
          <p>🔍 Finding hospitals near you...</p>
        </div>
      </div>
      <div style="text-align: center; margin-top: 2rem;">
        <a href="/appointments" class="btn-secondary cursor-target" style="display: inline-block; padding: 1rem 2rem; background: linear-gradient(135deg, #4d7cff 0%, #3a5fd9 100%); color: white; text-decoration: none; border-radius: 25px; font-weight: 600; transition: all 0.3s; box-shadow: 0 4px 15px rgba(77, 124, 255, 0.3);" onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 6px 20px rgba(77, 124, 255, 0.5)';" onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 4px 15px rgba(77, 124, 255, 0.3)';">
          📅 View All Available Doctors & Book Appointment
        </a>
      </div>
    `;
    
    // Add CSS for hospital cards
    if (!document.getElementById('hospital-finder-styles')) {
      const style = document.createElement('style');
      style.id = 'hospital-finder-styles';
      style.textContent = `
        .hospital-card {
          background: rgba(18, 32, 58, 0.8);
          border: 1px solid rgba(77, 124, 255, 0.3);
          border-radius: 20px;
          padding: 2rem;
          transition: all 0.3s;
        }
        
        .hospital-card:hover {
          transform: translateY(-5px);
          border-color: var(--primary);
          box-shadow: 0 10px 30px rgba(77, 124, 255, 0.3);
        }
        
        .hospital-book-btn:hover {
          transform: translateY(-2px);
          box-shadow: 0 5px 15px rgba(77, 124, 255, 0.4);
        }
        
        .hospital-icon {
          font-size: 3rem;
          margin-bottom: 1rem;
        }
        
        .hospital-name {
          font-size: 1.3rem;
          color: var(--text-light);
          margin-bottom: 0.5rem;
        }
        
        .hospital-location {
          color: var(--text-gray);
          font-size: 0.95rem;
          margin-bottom: 0.5rem;
        }
        
        .hospital-distance {
          color: var(--primary);
          font-weight: 600;
          margin-bottom: 0.5rem;
        }
        
        .hospital-rating {
          color: #ffd700;
          margin-bottom: 1rem;
        }
        
        .hospital-description {
          color: var(--text-gray);
          font-size: 0.9rem;
          margin-bottom: 1rem;
          line-height: 1.5;
        }
        
        .hospital-specialties {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
        }
        
        .specialty-tag {
          background: rgba(77, 124, 255, 0.2);
          color: var(--primary);
          padding: 0.25rem 0.75rem;
          border-radius: 15px;
          font-size: 0.85rem;
        }
      `;
      document.head.appendChild(style);
    }
    
    // Insert after report section
    reportSection.insertAdjacentElement('afterend', hospitalsSection);
    
    // Show location prompt and load hospitals
    getUserLocation().then(location => {
      return findNearbyHospitals(5);
    }).then(hospitals => {
      displayHospitals(hospitals);
    }).catch(error => {
      console.error('Error:', error);
      document.getElementById('hospitalsContainer').innerHTML = `
        <div style="text-align: center; padding: 2rem; color: var(--text-gray);">
          <p>❌ Unable to load hospitals. Please try again later.</p>
        </div>
      `;
    });
  }

  // Auto-initialize on page load
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeAfterAnalysis);
  } else {
    initializeAfterAnalysis();
  }

  // Make functions available globally
  window.HospitalFinder = {
    getUserLocation,
    findNearbyHospitals,
    displayHospitals,
    initialize: initializeAfterAnalysis
  };

})();
