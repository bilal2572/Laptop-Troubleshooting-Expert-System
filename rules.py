rules = [

    # ---------------- POWER & STARTUP ----------------
    {
        "conditions": {"power_on": False, "charging_light": False},
        "conclusion": "Faulty charger or power cable."
    },
    {
        "conditions": {"power_on": False, "charging_light": True},
        "conclusion": "Battery failure likely."
    },
    {
        "conditions": {"power_on": True, "screen_black": True},
        "conclusion": "Display or GPU issue."
    },
    {
        "conditions": {"restarts_on_startup": True},
        "conclusion": "Operating system may be corrupted."
    },
    {
        "conditions": {"power_on": False, "battery_removed_works": True},
        "conclusion": "Battery is dead and needs replacement."
    },

    # ---------------- PERFORMANCE ----------------
    {
        "conditions": {"slow_performance": True, "many_apps_running": True},
        "conclusion": "High CPU or RAM usage."
    },
    {
        "conditions": {"slow_performance": True, "disk_full": True},
        "conclusion": "Insufficient disk space."
    },
    {
        "conditions": {"freezing": True, "long_uptime": True},
        "conclusion": "Memory exhaustion."
    },
    {
        "conditions": {"improves_after_restart": True},
        "conclusion": "Temporary software overload."
    },

    # ---------------- OVERHEATING ----------------
    {
        "conditions": {"overheating": True, "fan_loud": True},
        "conclusion": "Dust in cooling system."
    },
    {
        "conditions": {"overheating": True, "sudden_shutdown": True},
        "conclusion": "Thermal protection activated."
    },
    {
        "conditions": {"overheating": True, "used_on_bed": True},
        "conclusion": "Air vents blocked."
    },

    # ---------------- NETWORK ----------------
    {
        "conditions": {"wifi_not_visible": True, "other_devices_work": True},
        "conclusion": "Wi-Fi adapter disabled."
    },
    {
        "conditions": {"wifi_connected": True, "internet_slow": True},
        "conclusion": "Network congestion."
    },
    {
        "conditions": {"wifi_disconnects": True, "weak_signal": True},
        "conclusion": "Too far from router."
    },
    {
        "conditions": {"wifi_not_connecting": True, "airplane_mode": True},
        "conclusion": "Airplane mode blocking connection."
    },

    # ---------------- BATTERY ----------------
    {
        "conditions": {"battery_drains_fast": True, "brightness_high": True},
        "conclusion": "High power consumption."
    },
    {
        "conditions": {"battery_not_charging": True},
        "conclusion": "Charging port or adapter issue."
    },
    {
        "conditions": {"battery_percentage_jumps": True},
        "conclusion": "Battery calibration issue."
    },

    # ---------------- PERIPHERALS ----------------
    {
        "conditions": {"no_sound": True, "not_muted": True},
        "conclusion": "Audio driver issue."
    },
    {
        "conditions": {"keyboard_not_working": True, "external_keyboard_works": True},
        "conclusion": "Internal keyboard failure."
    },
    {
        "conditions": {"touchpad_not_working": True, "external_mouse_works": True},
        "conclusion": "Touchpad driver disabled."
    },
    {
        "conditions": {"usb_not_detected": True, "usb_works_elsewhere": True},
        "conclusion": "USB port driver outdated."
    },
    {
        "conditions": {"webcam_not_working": True, "camera_permission_disabled": True},
        "conclusion": "Camera permissions blocking access."
    },
    {
        "conditions": {"mic_not_working": True, "mic_not_muted": True},
        "conclusion": "Microphone driver issue."
    }
]