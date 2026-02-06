def calculate_weights(alpha):
    """Calculate weights using final formula."""
    w_cache = 0.9 - 0.8 * alpha
    w_shadow = -alpha**2 + alpha + 0.25
    w_cbs = 0.1 + 0.8 * alpha
    return w_cache, w_shadow, w_cbs


def allocate_time(alpha, total_time_ms=10000):
    """Allocate total time to sources based on alpha."""
    w_cache, w_shadow, w_cbs = calculate_weights(alpha)
    total_weight = w_cache + w_shadow + w_cbs
    
    t_cache = (w_cache / total_weight) * total_time_ms
    t_shadow = (w_shadow / total_weight) * total_time_ms
    t_cbs = (w_cbs / total_weight) * total_time_ms
    return t_cache, t_shadow, t_cbs


def scenario_1(alpha):
    """
    Scenario 1: Cache HIT
    - Check cache 
    - Continue to CBS with remaining time
    - Return CBS data
    """
    print("=" * 70)
    print("SCENARIO 1: CACHE HIT")
    print("=" * 70)
    print(f"Alpha: {alpha}")
    print(f"Total time budget: 10 seconds (10000 ms)")

     # Initial allocation
    t_cache, t_shadow, t_cbs = allocate_time(alpha)
    print(f"\nInitial time allocation:")
    print(f"  Cache:  {t_cache/1000:.2f}s ({t_cache:.0f}ms)")
    print(f"  Shadow: {t_shadow/1000:.2f}s ({t_shadow:.0f}ms) - SKIPPED (cache hit)")
    print(f"  CBS:    {t_cbs/1000:.2f}s ({t_cbs:.0f}ms)")

     # Cache hits 
    cache_used_ms = 500  # Cache hit in 500ms
    remaining_ms = 10000 - cache_used_ms
    
    print(f"\n1. Check Cache:")
    print(f"   - Cache HIT after {cache_used_ms}ms")
    print(f"   - Time remaining: {remaining_ms/1000:.2f}s ({remaining_ms:.0f}ms)")
    print("Skip Shadow DB")


    # All remaining time goes to CBS
    print(f"\n2. Continue to CBS:")
    print(f"   - Allocate ALL remaining time to CBS: {remaining_ms/1000:.2f}s")
    
    # Assume CBS takes some time
    cbs_used_ms = 3000  # CBS responds in 3 seconds
    if cbs_used_ms <= remaining_ms:
        print(f"   - CBS SUCCESS after {cbs_used_ms}ms")
        print(f"   - Total time used: {(cache_used_ms + cbs_used_ms)/1000:.2f}s")
        print(f"   - Time saved: {(remaining_ms - cbs_used_ms)/1000:.2f}s unused")
        
        print(f"\n RESULT: You got data from CBS with cache hit")
        print(f"  Source: CBS (fresh data)")
        print("Cache was: HIT")
        print(f"  Total latency: {(cache_used_ms + cbs_used_ms)/1000:.2f} seconds")
    else:
        print(f"- CBS TIMEOUT (took > {remaining_ms/1000:.2f}s)")
        print(f"  FALLBACK: Return cached data")
        print(f"  Source: CACHE (stale data)")
        print(f"  Total latency: {cache_used_ms/1000:.2f} seconds")
    
    return cache_used_ms + min(cbs_used_ms, remaining_ms)



def scenario_2(alpha):
    """
    Scenario 2: Cache MISS
    - Check cache (miss after 2s)
    - Reallocate time to Shadow + CBS
    - Try Shadow (takes 3s)
    - Continue to CBS
    - Return CBS data
    """
    print("\n" + "=" * 70)
    print("SCENARIO 2: CACHE MISS")
    print("=" * 70)
    print(f"Alpha: {alpha}")
    print(f"Total time budget: 10 seconds (10000 ms)")


    # Initial allocation
    t_cache, t_shadow, t_cbs = allocate_time(alpha)
    print(f"\nInitial time allocation:")
    print(f"  Cache:  {t_cache/1000:.2f}s ({t_cache:.0f}ms)")
    print(f"  Shadow: {t_shadow/1000:.2f}s ({t_shadow:.0f}ms)")
    print(f"  CBS:    {t_cbs/1000:.2f}s ({t_cbs:.0f}ms)")
    
    # Cache misses after 2 seconds
    cache_used_ms = 2000  # Cache miss after 2s
    remaining_ms = 10000 - cache_used_ms
    
    print(f"\n1. Check Cache:")
    print(f"   - Cache MISS after {cache_used_ms}ms")
    print(f"   - Time remaining: {remaining_ms/1000:.2f}s ({remaining_ms:.0f}ms)")

    
     #Recalculate weights for remaining sources
    w_cache, w_shadow, w_cbs = calculate_weights(alpha)
    remaining_weight = w_shadow + w_cbs
    
    # Reallocate remaining time
    t_shadow_new = (w_shadow / remaining_weight) * remaining_ms
    t_cbs_new = (w_cbs / remaining_weight) * remaining_ms
    
    print(f"\n2. Reallocate time to Shadow + CBS:")
    print(f"   - Shadow weight: {w_shadow:.3f}, CBS weight: {w_cbs:.3f}")
    print(f"   - Shadow gets: {t_shadow_new/1000:.2f}s ({t_shadow_new:.0f}ms)")
    print(f"   - CBS gets:    {t_cbs_new/1000:.2f}s ({t_cbs_new:.0f}ms)")
    

     # Try Shadow DB
    shadow_used_ms = 3000  # Shadow takes 3 seconds
    print(f"\n3. Try Shadow DB:")
    print(f"   - Allocated: {t_shadow_new/1000:.2f}s")
    print(f"   - Used: {shadow_used_ms/1000:.2f}s")
    

    if shadow_used_ms <= t_shadow_new:
        print(f"   - Shadow COMPLETED within budget")
        remaining_after_shadow = remaining_ms - shadow_used_ms
        print(f"   - Time after Shadow: {remaining_after_shadow/1000:.2f}s")
        
        # All remaining time to CBS
        print(f"\n4. Continue to CBS:")
        print(f"   - Allocate ALL remaining time to CBS: {remaining_after_shadow/1000:.2f}s")



        cbs_used_ms = 4000  # CBS takes 2 seconds
        if cbs_used_ms <= remaining_after_shadow:
            print(f"   - CBS SUCCESS after {cbs_used_ms}ms")
            total_used = cache_used_ms + shadow_used_ms + cbs_used_ms
            print(f"   - Total time used: {total_used/1000:.2f}s")
            print(f"   - Time saved: {(10000 - total_used)/1000:.2f}s unused")
            
            print(f"\n RESULT: You got data from CBS with cache miss")
            print(f"  Source: CBS (fresh data)")
            print(f"  Path: Cache(MISS) → Shadow → CBS")
            print(f"  Total latency: {total_used/1000:.2f} seconds")
            return total_used
        else:
            print(f"   - CBS TIMEOUT (needed > {remaining_after_shadow/1000:.2f}s)")
            print(f"\n RESULT: Shadow data returned (CBS timeout)")
            print(f"  Source: SHADOW_DB")
            print(f"  Total latency: {(cache_used_ms + shadow_used_ms)/1000:.2f}s")
            return cache_used_ms + shadow_used_ms
    else:
        print(f"   - Shadow TIMEOUT (took > {t_shadow_new/1000:.2f}s)")
        print(f"   - Try CBS with remaining time")



    #Try CBS with whatever time is left
        cbs_time_left = remaining_ms - t_shadow_new
        print(f"\n4. Try CBS (emergency):")
        print(f"   - Time left for CBS: {cbs_time_left/1000:.2f}s")
        
        if cbs_time_left > 0:
            cbs_used_ms = min(1500, cbs_time_left)  # CBS tries fast
            print(f"   - CBS attempts in {cbs_used_ms}ms")
            if cbs_used_ms <= cbs_time_left:
                print(f"\n  RESULT: CBS succeeded in emergency mode")
                total_used = cache_used_ms + t_shadow_new + cbs_used_ms
                return total_used
        
        print(f"\n RESULT: All sources failed")
        print(f"  Error: Timeout")
        return 10000  # Full timeout    



def interactive_simulator():
    """Interactive simulation."""
    print("=" * 70)
    print("BANKING FALLBACK SIMULATOR")
    print("=" * 70)
    
    try:
        alpha = float(input("Enter alpha (0-1, 0=speed, 1=accuracy): "))
        
        if not 0 <= alpha <= 1:
            print("Error: Alpha must be between 0 and 1")
            return
        
        cache_hit=False
        
        if cache_hit:
            scenario_1(alpha)
        else:
            scenario_2(alpha)  

    except ValueError:
        print("Please enter a valid number")
    except KeyboardInterrupt:
        print("\n\nSimulation cancelled")          

#calculate_weights(0.3)
#allocate_time(0.3)
#scenario_2(0.3)
interactive_simulator()