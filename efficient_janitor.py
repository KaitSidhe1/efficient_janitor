def efficient_janitor(weights):
    num_trips = 0
    while weights:
        bag = weights.pop()
        best_match_index = -1
        for i in range(len(weights)):
            total_weight = bag + weights[i]
            if total_weight <= 3.0:
                if (best_match_index == -1) or (total_weight > (bag + weights[best_match_index])):
                    best_match_index = i
                    
        if best_match_index != -1:
            weights.pop(best_match_index)
        num_trips += 1

    return num_trips