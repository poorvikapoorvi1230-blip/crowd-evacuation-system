# alert_system.py - NEW FILE

import numpy as np
from datetime import datetime

class AlertSystem:
    def __init__(self):
        self.thresholds = {
            'density_high': 5,        # People per cell
            'density_critical': 8,
            'people_high': 30,        # Total people
            'people_critical': 50,
            'evacuation_time_high': 30,  # Seconds
            'evacuation_time_critical': 60,
            'blocked_exit': True
        }
        self.alerts = []
        self.alert_history = []
    
    def check_conditions(self, density_grid, total_people, path, exits):
        """Check all conditions and return list of alerts"""
        alerts = []
        rows, cols = density_grid.shape
        max_density = np.max(density_grid)
        avg_density = np.mean(density_grid)
        
        # 1. Check density
        if max_density >= self.thresholds['density_critical']:
            max_pos = np.unravel_index(np.argmax(density_grid), density_grid.shape)
            alerts.append({
                'type': 'CRITICAL',
                'message': f'Extreme congestion at cell {max_pos} ({max_density:.1f} people)',
                'severity': 3,
                'timestamp': datetime.now().isoformat(),
                'action': 'Redirect crowd to alternate exits'
            })
        elif max_density >= self.thresholds['density_high']:
            alerts.append({
                'type': 'WARNING',
                'message': f'High density detected (max: {max_density:.1f} people/cell)',
                'severity': 2,
                'timestamp': datetime.now().isoformat(),
                'action': 'Monitor closely'
            })
        
        # 2. Check total people
        if total_people >= self.thresholds['people_critical']:
            alerts.append({
                'type': 'CRITICAL',
                'message': f'Overcrowding: {total_people} people detected',
                'severity': 3,
                'timestamp': datetime.now().isoformat(),
                'action': 'Initiate emergency protocols'
            })
        elif total_people >= self.thresholds['people_high']:
            alerts.append({
                'type': 'WARNING',
                'message': f'High occupancy: {total_people} people',
                'severity': 2,
                'timestamp': datetime.now().isoformat(),
                'action': 'Prepare for evacuation'
            })
        
        # 3. Check if exits are blocked
        if exits:
            for ex, ey in exits:
                cell_r = ey // 50
                cell_c = ex // 50
                if 0 <= cell_r < rows and 0 <= cell_c < cols:
                    if density_grid[cell_r][cell_c] > 5:
                        alerts.append({
                            'type': 'CRITICAL',
                            'message': f'Exit at ({ex}, {ey}) is blocked!',
                            'severity': 3,
                            'timestamp': datetime.now().isoformat(),
                            'action': 'Direct to other exits immediately'
                        })
        
        # 4. Check path availability
        if path is None or len(path) < 2:
            alerts.append({
                'type': 'CRITICAL',
                'message': 'No evacuation path available!',
                'severity': 3,
                'timestamp': datetime.now().isoformat(),
                'action': 'Emergency: Clear pathways'
            })
        
        # Store alerts
        self.alerts = alerts
        self.alert_history.extend(alerts)
        
        return alerts
    
    def get_active_alerts(self):
        """Get only the most recent critical alerts"""
        return [a for a in self.alerts if a['severity'] >= 2]
    
    def get_alert_summary(self):
        """Get summary of all alerts"""
        if not self.alerts:
            return "✅ All clear"
        
        critical = len([a for a in self.alerts if a['severity'] == 3])
        warnings = len([a for a in self.alerts if a['severity'] == 2])
        
        if critical > 0:
            return f"🚨 {critical} critical, {warnings} warnings"
        elif warnings > 0:
            return f"⚠️ {warnings} warnings"
        else:
            return "ℹ️ Informational"