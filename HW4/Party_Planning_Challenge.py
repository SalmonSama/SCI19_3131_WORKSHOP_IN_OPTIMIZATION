# Bonus Challenge: Party Planning Simulation

def run_party_plan():
    """Simulates the optimal plan to verify time and cost."""
    
    # Initial State
    state = {
        "money": 500,
        "time_left": 8,
        "has_decorations": False,
        "is_decorated": False,
        "food_count": 0,
        "has_drinks": False,
        "has_music": False,
        "guests_invited": False,
        "has_ingredients": False
    }

    print("🏆 Party Planning Challenge Simulation")
    print("=" * 50)
    print(f"Initial State: Money ${state['money']}, Time {state['time_left']}hrs")
    print("-" * 50)

    # --- Plan Execution ---
    
    # Phase 1: Initial Errands (2 hours)
    print("Phase 1: Buying Decorations, Inviting Guests, Setting up Music (2 hours pass)")
    state["money"] -= 100  # BuyDecorations
    state["has_decorations"] = True
    state["guests_invited"] = True # InviteGuests
    state["has_music"] = True      # SetupMusic
    state["time_left"] -= 2
    print(f"Status: Money ${state['money']}, Time Left {state['time_left']}hrs. Decorations bought.")

    # Phase 2: Decorating and Shopping (3 hours)
    print("\nPhase 2: Decorating the House and Shopping Trip (3 hours pass)")
    state["is_decorated"] = True # Decorate
    
    # Shopping costs
    state["money"] -= 30  # Buy Pizza
    state["money"] -= 80  # Buy Cake
    state["money"] -= 60  # Buy Drinks
    state["money"] -= 40  # Buy Ingredients
    
    state["food_count"] += 2 # Pizza, Cake
    state["has_drinks"] = True
    state["has_ingredients"] = True
    state["time_left"] -= 3
    print(f"Status: Money ${state['money']}, Time Left {state['time_left']}hrs. House decorated, food/drinks bought.")

    # Phase 3: Cooking (2 hours)
    print("\nPhase 3: Cooking the final dish (2 hours pass)")
    state["food_count"] += 1 # Cooked Dish
    state["time_left"] -= 2
    print(f"Status: Money ${state['money']}, Time Left {state['time_left']}hrs. Cooking complete.")
    
    # --- Final Check ---
    print("-" * 50)
    print("\n🏁 Final Result Check:")
    
    goals_met = (
        state["is_decorated"] and
        state["food_count"] >= 3 and
        state["has_drinks"] and
        state["has_music"] and
        state["guests_invited"]
    )
    
    print(f"  House Decorated: {state['is_decorated']}")
    print(f"  Food Items Ready: {state['food_count']} (Goal: >=3)")
    print(f"  Drinks Ready: {state['has_drinks']}")
    print(f"  Music Ready: {state['has_music']}")
    print(f"  Guests Invited: {state['guests_invited']}")
    print("-" * 20)
    print(f"  Final Cost: ${500 - state['money']}")
    print(f"  Time Remaining: {state['time_left']} hours")
    
    if goals_met and state['time_left'] >= 0:
        print("\n✅ Success! The party is ready on time and within budget.")
    else:
        print("\n❌ Failure! Not all goals were met.")

# Run the simulation
run_party_plan()