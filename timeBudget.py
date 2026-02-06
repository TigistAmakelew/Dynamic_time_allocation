def calculate_weight(alpha):
    wc=0.9-0.8*alpha
    ws=-alpha*alpha + alpha +0.25
    wcbs=0.1+0.8*alpha
    return wc,ws,wcbs

def allocate_time(alpha,T=10000):
    wc,ws,wcbs=calculate_weight(alpha)
    total_weight=wc+ws+wcbs
    tc=(wc/total_weight)*T
    ts=(ws/total_weight)*T
    tcbs=(wcbs/total_weight)*T
    # print(f"{tc:.2f}")
    return tc,ts,tcbs

def scenario_1(alpha):
    """
    Scenario 1: Cache HIT
    - Check cache 
    - Continue to CBS with remaining time
    - Return CBS data
    """

    print("=" *70)
    print("scenario 1: Cache Hit")
    print("=" * 70)
    print(f"Alpha: {alpha}")
    print("Total Time: 10000s")

    #Initial allocation
    tc,ts,tcbs=allocate_time(alpha) # print(f"{tc:.2f}")
    T=10000
    print(f"\ncache time budget : {tc:.2f}")
    cache_used=2000
    remain_time=T -cache_used

    print("cache check")
    print(f"Cache Hit after {cache_used}")
    print(f"Remain time: {remain_time}")
    print("skip shadow")

    print("\ncontinue to CBS")
    print(f"allcocate all remain time to cbs: {remain_time:.2f}")
    cbs_used=9000
    if cbs_used <= remain_time:
        print(f"cbs success after {cbs_used}")
        print("you got data from cbs with cache hit")
        print("source: CBS")
        print(f"Total_time_used: {cache_used + cbs_used}")
        print(f"Time_saved: {remain_time-cbs_used}")

    else:
        print(f"CBS timeout (took >{remain_time:.2f})")  
        print("Fallback: return cache data")  
        print("source: cache")

        return cache_used + min(cbs_used,remain_time)
    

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

    tc,ts,tcbs=allocate_time(alpha) 
    T=10000
    print(f"\ncache time budget {tc:.2f}")
    print(f"shadow time budget {ts:.2f}")
    print(f"CBS time budget {tcbs:.2f}")

    cache_used=3000
    remain_time=T -cache_used

    print("\ncache check")
    print(f"CACHE MIS after {cache_used:.2f}")
    print(f"remain time {remain_time}")

    #Realocate remaining weight
    wc,ws,wcbs=calculate_weight(alpha)
    total_weight_new = ws+wcbs
    #Reallocate remaining time
    ts_new=(ws/total_weight_new)*T 
    tcbs_new=(wcbs/total_weight_new)*T 
     
    print(f"\nnew total weight {total_weight_new:.2f}")
    print(f"new time budget for shadow {ts_new:.2f}")
    print(f"new time budget for CBS {tcbs_new:.2f}")

    shadow_used=2000
    print(f"\ntry shadow db with {ts_new:.2f}")

    if shadow_used <= ts_new:
        print(f"shadow db completed with {shadow_used}")
        remain_time_afterShadow=remain_time-shadow_used
        print(f"remain time {remain_time_afterShadow}")

        print("\ncontinue to CBS")
        print(f"allocate all remain time to CBS:{remain_time_afterShadow}")

        cbs_used=3000
        if cbs_used<=remain_time_afterShadow:
            print(f"CBS SUCCESS after {cbs_used}ms")
            total_time_used=remain_time_afterShadow + cbs_used
            print(f"RESULT: You got data from CBS with cache miss")
            print(f"total time used: {total_time_used}")
            print(f"time saved: {T - total_time_used}")
    
            return total_time_used
        else:
            print(f"CBS TIMEOUT (needed > {remain_time_afterShadow:.2f})")
            print(f"RESULT: Shadow data returned (CBS timeout)")
            print(f"Source: SHADOW_DB")
            print(f"total time used{cache_used + shadow_used}")

            return cache_used + shadow_used
    else:
        print(f"Shadow TIMEOUT (took > {ts_new:.2f})")
        print(f"Try CBS with remaining time")
    
 
    #Try CBS with whatever time is left
    cbs_time_left=remain_time-ts_new
    print(f"\nTry CBS (emergency):")
    print(f"Time left for CBS: {cbs_time_left:.2f}") 
    
    if cbs_time_left >0:
        cbs_used=2000
        print(f"CBS attempts in {cbs_used}ms")
        if cbs_used <= cbs_time_left:
            print(f"\n RESULT: CBS succeeded in emergency mode")
            total_used = cache_used + ts_new + cbs_used
            return total_used    
        




def interactive_simulator():
    """Interactive simulation."""
    print("=" * 70)
    print("FALLBACK SIMULATOR")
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

