def calculate_efficiency(flow, head, power):
    if power == 0:
        return 0
    return (flow * head) / power
