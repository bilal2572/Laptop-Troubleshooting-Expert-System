from rules import rules
from inference import forward_chaining

def ask(question):
    return input(question + " (yes/no): ").lower() == "yes"

def collect_facts():
    return {
        "power_on": ask("Does the laptop power on?"),
        "charging_light": ask("Is the charging light on?"),
        "screen_black": ask("Is the screen black?"),
        "restarts_on_startup": ask("Does it restart during startup?"),
        "battery_removed_works": ask("Does it work when battery removed?"),
        "slow_performance": ask("Is performance slow?"),
        "many_apps_running": ask("Are many applications running?"),
        "disk_full": ask("Is disk usage above 90%?"),
        "freezing": ask("Does it freeze frequently?"),
        "long_uptime": ask("Has it been running for a long time?"),
        "improves_after_restart": ask("Does performance improve after restart?"),
        "overheating": ask("Is the laptop overheating?"),
        "fan_loud": ask("Is the fan loud?"),
        "sudden_shutdown": ask("Does it shut down suddenly?"),
        "used_on_bed": ask("Is it used on soft surfaces?"),
        "wifi_not_visible": ask("Is Wi-Fi not visible?"),
        "other_devices_work": ask("Do other devices see the Wi-Fi?"),
        "wifi_connected": ask("Is Wi-Fi connected?"),
        "internet_slow": ask("Is internet slow?"),
        "wifi_disconnects": ask("Does Wi-Fi disconnect frequently?"),
        "weak_signal": ask("Is signal weak?"),
        "wifi_not_connecting": ask("Cannot connect to Wi-Fi?"),
        "airplane_mode": ask("Is airplane mode enabled?"),
        "battery_drains_fast": ask("Does battery drain fast?"),
        "brightness_high": ask("Is brightness high?"),
        "battery_not_charging": ask("Is battery not charging?"),
        "battery_percentage_jumps": ask("Does battery % jump suddenly?"),
        "no_sound": ask("Is there no sound?"),
        "not_muted": ask("Is system not muted?"),
        "keyboard_not_working": ask("Is keyboard not working?"),
        "external_keyboard_works": ask("Does external keyboard work?"),
        "touchpad_not_working": ask("Is touchpad not working?"),
        "external_mouse_works": ask("Does external mouse work?"),
        "usb_not_detected": ask("Is USB not detected?"),
        "usb_works_elsewhere": ask("Does USB work on another PC?"),
        "webcam_not_working": ask("Is webcam not working?"),
        "camera_permission_disabled": ask("Are camera permissions disabled?"),
        "mic_not_working": ask("Is microphone not working?"),
        "mic_not_muted": ask("Is microphone not muted?")
    }

def main():
    print("\nLaptop Troubleshooting Expert System\n")
    facts = collect_facts()
    results = forward_chaining(facts, rules)

    print("\nDiagnosis Results:")
    for result in results:
        print("-", result)

if __name__ == "__main__":
    main()