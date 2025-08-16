from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
from intrusion_prevention.detector import IntrusionDetector
from resource_allocation.allocator import ResourceAllocator
import random
import threading
import time

app = Flask(__name__)
socketio = SocketIO(app)

# Initialize detectors and allocators
detector = IntrusionDetector()
nodes = ['node1', 'node2']
resources = {'cpu': 100, 'memory': 512, 'bandwidth': 1000}
allocator = ResourceAllocator(nodes, resources)

def update_metrics():
    """Background thread to emit metrics continuously."""
    while True:
        metrics = {
            "node1": {
                "cpu": random.randint(10, 50),
                "memory": random.randint(128, 256),
                "bandwidth": random.randint(300, 500)
            },
            "node2": {
                "cpu": random.randint(10, 50),
                "memory": random.randint(64, 128),
                "bandwidth": random.randint(200, 300)
            }
        }
        socketio.emit('update_metrics', metrics)  # Emit event

        # Check if resources are in the normal range
        normal = all(
            10 <= metrics[node]['cpu'] <= 70 and 
            64 <= metrics[node]['memory'] <= 300 and 
            200 <= metrics[node]['bandwidth'] <= 800
            for node in metrics
        )
        
        if normal:
            socketio.emit('resource_normal', "Resources are within normal limits.")

        # Only emit vehicle detection when a red car (your car) is detected
        if random.random() < 0.3:
            vehicles = [
                {"id": 1, "color": "red", "type": "detected"},  # Your car (Red)
                {"id": 2, "color": "blue", "type": "normal"},  # Side car (Blue)
                {"id": 3, "color": "blue", "type": "normal"},  # Another side car (Blue)
                {"id": 4, "color": "blue", "type": "normal"}   # One more car (Blue)
            ]
            # Notify only when the red car is present
            red_car_detected = any(vehicle["color"] == "red" for vehicle in vehicles)
            if red_car_detected:
                socketio.emit('vehicle_detected', vehicles)

        # ❌ Removed random intrusion detection for manual-only triggering

        time.sleep(2)  # Adjust speed for smoother animations

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/simulate_attack', methods=['POST'])
def simulate_attack():
    """Simulate a manual malware attack."""
    packet = "malicious_payload detected"
    action = detector.detect_intrusion(packet)
    socketio.emit('intrusion_detected', f"Manual Intrusion detected! Action: {action}. Intrusion stopped.")
    
    return jsonify({"intrusion_action": action})

if __name__ == '__main__':
    # Start background thread for real-time updates
    threading.Thread(target=update_metrics, daemon=True).start()
    socketio.run(app, debug=True)
