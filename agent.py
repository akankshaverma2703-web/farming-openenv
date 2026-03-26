def agent(state):
    if state["moisture"] < 45:
        return 1
    return 0