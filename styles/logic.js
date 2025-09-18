document.addEventListener('DOMContentLoaded', function () {
  // --- Initialize Leaflet Map ---
  function initMap() {
    const mapDataElement = document.getElementById('map-locations-data');
    if (!mapDataElement) {
      console.error('Map data not found!');
      return;
    }

    const locations = JSON.parse(mapDataElement.textContent);
    if (locations.length === 0) {
      console.warn('No locations to display on the map.');
      // Set a default view if no locations exist
      const map = L.map('mapid').setView([30.3782, 76.7807], 9); // Default to Ambala
       L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 18,
        attribution: '© OpenStreetMap contributors'
      }).addTo(map);
      return;
    }

    // Set map view to the first location's coordinates
    const map = L.map('mapid').setView([locations[0].latitude, locations[0].longitude], 10);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 18,
      attribution: '© OpenStreetMap contributors'
    }).addTo(map);

    // Define custom icons for different risk levels
    const riskIcons = {
      LOW: L.icon({ iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-blue.png', iconSize: [25, 41], iconAnchor: [12, 41], popupAnchor: [1, -34], shadowSize: [41, 41] }),
      MEDIUM: L.icon({ iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-gold.png', iconSize: [25, 41], iconAnchor: [12, 41], popupAnchor: [1, -34], shadowSize: [41, 41] }),
      HIGH: L.icon({ iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-orange.png', iconSize: [25, 41], iconAnchor: [12, 41], popupAnchor: [1, -34], shadowSize: [41, 41] }),
      SEVERE: L.icon({ iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-red.png', iconSize: [25, 41], iconAnchor: [12, 41], popupAnchor: [1, -34], shadowSize: [41, 41] }),
    };

    // Add a marker for each location
    locations.forEach(loc => {
      const icon = riskIcons[loc.risk] || riskIcons['LOW'];
      L.marker([loc.latitude, loc.longitude], { icon: icon })
        .addTo(map)
        .bindPopup(`<b>${loc.name}</b><br>Risk Level: ${loc.risk}`);
    });
  }

  // --- Initialize Chart.js ---
  function initChart() {
    const chartDataElement = document.getElementById('chart-data');
    if (!chartDataElement) {
      console.error('Chart data not found!');
      return;
    }
    const chartData = JSON.parse(chartDataElement.textContent);

    const canvas = document.getElementById('sensorChart');
    if (!canvas) return;

    if (Object.keys(chartData).length === 0 || !chartData.labels || chartData.labels.length === 0) {
        console.warn('No data available for the chart.');
        const ctx = canvas.getContext('2d');
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.font = '16px Arial';
        ctx.fillText('No sensor data available for this location.', canvas.width / 2, canvas.height / 2);
        return;
    }


    const ctx = canvas.getContext('2d');
    new Chart(ctx, {
      type: 'line',
      data: {
        labels: chartData.labels,
        datasets: [
          {
            label: `Rainfall (mm) in ${chartData.location_name}`,
            data: chartData.rainfall,
            borderColor: 'rgba(54, 162, 235, 1)',
            backgroundColor: 'rgba(54, 162, 235, 0.2)',
            borderWidth: 2,
            tension: 0.1,
            yAxisID: 'y',
          },
          {
            label: `River Level (m) in ${chartData.location_name}`,
            data: chartData.river_level,
            borderColor: 'rgba(255, 99, 132, 1)',
            backgroundColor: 'rgba(255, 99, 132, 0.2)',
            borderWidth: 2,
            tension: 0.1,
            yAxisID: 'y1',
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: {
            type: 'linear',
            display: true,
            position: 'left',
            title: {
              display: true,
              text: 'Rainfall (mm)'
            }
          },
          y1: {
            type: 'linear',
            display: true,
            position: 'right',
            title: {
              display: true,
              text: 'River Level (m)'
            },
            grid: {
              drawOnChartArea: false, // only draw grid lines for the first Y axis
            },
          }
        }
      }
    });
  }

  initMap();
  initChart();
});

