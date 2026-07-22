"""Functions to prevent a nuclear meltdown."""

def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature < 800 and neutrons_emitted > 500:
        if (temperature * neutrons_emitted) < 500000:
            return True     
    return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    power_percentage = (generated_power/theoretical_max_power)*100

    if power_percentage >= 80:
        return "green"
    elif  power_percentage < 80 and power_percentage >= 60:
        return "orange"
    elif  power_percentage < 60 and power_percentage >= 30:
        return "red"
    return "black"
    
def fail_safe(temperature, neutrons_produced_per_second, threshold):
    txnpps = temperature * neutrons_produced_per_second

    if txnpps < (threshold * 0.9):
        return "LOW"
    elif txnpps >= (threshold * 0.9) and txnpps < (threshold * 1.1):
        return "NORMAL"
    return "DANGER"