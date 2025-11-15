from collections import deque
import heapq

def perform_search(algorithm, start, goal):
    print("=" * 50)
    print(f"ALGORITHM: {algorithm}, FROM: {start} TO: {goal}")
    print("=" * 50)
    
    try:
        graph_dict = {
            "ارومیه": [
                ("تبریز", 140), 
                ("زنجان", 320),
                ("خوی", 100)
            ],
            "خوی": [
                ("ارومیه", 100),
                ("تبریز", 180),
                ("ماکو", 120)
            ],
            "ماکو": [
                ("خوی", 120)
            ],
            "تبریز": [
                ("ارومیه", 140),
                ("خوی", 180),
                ("زنجان", 280),
                ("میانه", 150),
                ("مراغه", 130)
            ],
            "مراغه": [
                ("تبریز", 130),
                ("میانه", 120),
                ("بناب", 80)
            ],
            "بناب": [
                ("مراغه", 80),
                ("میانه", 100)
            ],
            "میانه": [
                ("تبریز", 150),
                ("مراغه", 120),
                ("بناب", 100),
                ("زنجان", 180),
                ("تهران", 400)
            ],
            "زنجان": [
                ("ارومیه", 320),
                ("تبریز", 280),
                ("میانه", 180),
                ("قزوین", 150),
                ("همدان", 200),
                ("رشت", 300)
            ],
            "قزوین": [
                ("زنجان", 150),
                ("تهران", 160),
                ("همدان", 180),
                ("رشت", 170)
            ],
            "رشت": [
                ("زنجان", 300),
                ("قزوین", 170),
                ("ساری", 320),
                ("انزلی", 40)
            ],
            "انزلی": [
                ("رشت", 40)
            ],
            "ساری": [
                ("رشت", 320),
                ("گرگان", 180),
                ("مشهد", 650),
                ("تهران", 250)
            ],
            "گرگان": [
                ("ساری", 180),
                ("مشهد", 500)
            ],
            "تهران": [
                ("میانه", 400),
                ("قزوین", 160),
                ("ساری", 250),
                ("مشهد", 900),
                ("قم", 140),
                ("کرج", 40)
            ],
            "کرج": [
                ("تهران", 40),
                ("قزوین", 120)
            ],
            "قم": [
                ("تهران", 140),
                ("اراک", 140),
                ("اصفهان", 380)
            ],
            "اراک": [
                ("قم", 140),
                ("همدان", 180),
                ("اصفهان", 280),
                ("خرم‌آباد", 200)
            ],
            "همدان": [
                ("زنجان", 200),
                ("قزوین", 180),
                ("اراک", 180),
                ("کرمانشاه", 180),
                ("ملایر", 80)
            ],
            "ملایر": [
                ("همدان", 80),
                ("اراک", 100)
            ],
            "کرمانشاه": [
                ("همدان", 180),
                ("خرم‌آباد", 200),
                ("ایلام", 180)
            ],
            "ایلام": [
                ("کرمانشاه", 180)
            ],
            "خرم‌آباد": [
                ("اراک", 200),
                ("کرمانشاه", 200),
                ("اهواز", 300)
            ],
            "اهواز": [
                ("خرم‌آباد", 300),
                ("شوشتر", 120),
                ("آبادان", 180)
            ],
            "شوشتر": [
                ("اهواز", 120),
                ("دزفول", 60)
            ],
            "دزفول": [
                ("شوشتر", 60),
                ("اندیمشک", 50)
            ],
            "اندیمشک": [
                ("دزفول", 50)
            ],
            "آبادان": [
                ("اهواز", 180)
            ],
            "اصفهان": [
                ("قم", 380),
                ("اراک", 280),
                ("شیراز", 480),
                ("یزد", 320),
                ("کاشان", 220)
            ],
            "کاشان": [
                ("اصفهان", 220),
                ("قم", 160)
            ],
            "شیراز": [
                ("اصفهان", 480),
                ("بوشهر", 280),
                ("یزد", 450),
                ("بندرعباس", 600)
            ],
            "بوشهر": [
                ("شیراز", 280)
            ],
            "بندرعباس": [
                ("شیراز", 600)
            ],
            "یزد": [
                ("اصفهان", 320),
                ("شیراز", 450),
                ("کرمان", 350),
                ("مشهد", 800)
            ],
            "کرمان": [
                ("یزد", 350),
                ("مشهد", 700),
                ("زاهدان", 400)
            ],
            "زاهدان": [
                ("کرمان", 400)
            ],
            "مشهد": [
                ("تهران", 900),
                ("ساری", 650),
                ("گرگان", 500),
                ("یزد", 800),
                ("کرمان", 700),
                ("نیشابور", 120)
            ],
            "نیشابور": [
                ("مشهد", 120),
                ("سبزوار", 150)
            ],
            "سبزوار": [
                ("نیشابور", 150)
            ]
        }
        
        if start not in graph_dict:
            return ["error", f"شهر مبدأ '{start}' در گراف وجود ندارد"]
        if goal not in graph_dict:
            return ["error", f"شهر مقصد '{goal}' در گراف وجود ندارد"]
        
        print(f"شروع جستجو از '{start}' به '{goal}' با الگوریتم {algorithm}")
        print(f"تعداد شهرها در گراف: {len(graph_dict)}")
        
        if algorithm == "BFS":
            result = bfs_search(graph_dict, start, goal)
        elif algorithm == "DFS":
            result = dfs_search(graph_dict, start, goal)
        elif algorithm == "UCS":
            result = ucs_search(graph_dict, start, goal)
        else:
            return ["error", f"الگوریتم '{algorithm}' پشتیبانی نمی‌شود"]
        
        print("=" * 50)
        print(f"جستجو کامل شد")
        print("=" * 50)
        return result
        
    except Exception as e:
        error_msg = f"خطا در اجرای پایتون: {str(e)}"
        print(f"{error_msg}")
        import traceback
        traceback.print_exc()
        return ["error", error_msg]

def bfs_search(graph, start, goal):
    """
    جستجوی سطحی - کوتاه‌ترین مسیر از نظر تعداد گام‌ها
    """
    print("\nشروع الگوریتم BFS")
    
    queue = deque([(start, [start])])
    visited = set()
    expansion_order = []
    step = 0
    
    while queue:
        step += 1
        current_node, path = queue.popleft()
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        expansion_order.append(current_node)
        
        print(f"مرحله {step}: بازدید از '{current_node}' | مسیر: {path}")
        
        if current_node == goal:
            cost = calculate_path_cost(graph, path)
            print(f"BFS: هدف پیدا شد! مسیر: {path} | هزینه: {cost} کیلومتر")
            print(f"تعداد مراحل: {step} | تعداد شهرهای بازدید شده: {len(expansion_order)}")
            return ["success", path, expansion_order, cost]
        
        if current_node in graph:
            neighbors = graph[current_node]
            print(f"همسایه‌های '{current_node}': {[n[0] for n in neighbors]}")
            
            for neighbor, edge_cost in neighbors:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append((neighbor, new_path))
                    print(f"اضافه کردن '{neighbor}' به صف")
    
    print(f"BFS: هیچ مسیری از '{start}' به '{goal}' پیدا نشد")
    return ["error", f"هیچ مسیری از {start} به {goal} پیدا نشد"]

def dfs_search(graph, start, goal):
    """
    جستجوی عمقی - ممکن است مسیرهای طولانی‌تری را بررسی کند
    """
    print("\nشروع الگوریتم DFS")
    
    stack = [(start, [start])]
    visited = set()
    expansion_order = []
    step = 0
    
    while stack:
        step += 1
        current_node, path = stack.pop()
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        expansion_order.append(current_node)
        
        print(f"مرحله {step}: بازدید از '{current_node}' | مسیر: {path}")
        
        if current_node == goal:
            cost = calculate_path_cost(graph, path)
            print(f"DFS: هدف پیدا شد! مسیر: {path} | هزینه: {cost} کیلومتر")
            print(f"تعداد مراحل: {step} | تعداد شهرهای بازدید شده: {len(expansion_order)}")
            return ["success", path, expansion_order, cost]
        
        if current_node in graph:
            neighbors = list(reversed(graph[current_node]))
            print(f"همسایه‌های '{current_node}': {[n[0] for n in neighbors]}")
            
            for neighbor, edge_cost in neighbors:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    stack.append((neighbor, new_path))
                    print(f"اضافه کردن '{neighbor}' به پشته")
    
    print(f"DFS: هیچ مسیری از '{start}' به '{goal}' پیدا نشد")
    return ["error", f"هیچ مسیری از {start} به {goal} پیدا نشد"]

def ucs_search(graph, start, goal):
    """
    جستجوی یکنواخت - کوتاه‌ترین مسیر از نظر هزینه
    """
    print("\nشروع الگوریتم UCS")
    
    priority_queue = [(0, start, [start])]
    visited = set()
    expansion_order = []
    step = 0
    
    while priority_queue:
        step += 1
        cost, current_node, path = heapq.heappop(priority_queue)
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        expansion_order.append(current_node)
        
        print(f"مرحله {step}: بازدید از '{current_node}' | هزینه: {cost} | مسیر: {path}")
        
        if current_node == goal:
            print(f"UCS: هدف پیدا شد! مسیر: {path} | هزینه کل: {cost} کیلومتر")
            print(f"تعداد مراحل: {step} | تعداد شهرهای بازدید شده: {len(expansion_order)}")
            return ["success", path, expansion_order, cost]
        
        if current_node in graph:
            neighbors = graph[current_node]
            print(f"همسایه‌های '{current_node}': {neighbors}")
            
            for neighbor, edge_cost in neighbors:
                if neighbor not in visited:
                    new_cost = cost + edge_cost
                    new_path = path + [neighbor]
                    heapq.heappush(priority_queue, (new_cost, neighbor, new_path))
                    print(f"اضافه کردن '{neighbor}' با هزینه {new_cost}")
    
    print(f"UCS: هیچ مسیری از '{start}' به '{goal}' پیدا نشد")
    return ["error", f"هیچ مسیری از {start} به {goal} پیدا نشد"]

def calculate_path_cost(graph, path):
    """
    محاسبه هزینه کل مسیر
    """
    total_cost = 0
    for i in range(len(path) - 1):
        current_city = path[i]
        next_city = path[i + 1]
        
        found = False
        for neighbor, cost in graph.get(current_city, []):
            if neighbor == next_city:
                total_cost += cost
                found = True
                break
        
        if not found:
            print(f"هشدار: یالی بین '{current_city}' و '{next_city}' پیدا نشد")
    
    return total_cost

if __name__ == "__main__":
    test_cases = [
        ("ارومیه", "مشهد"),
        ("شیراز", "تبریز"), 
        ("یزد", "رشت"),
        ("بوشهر", "مشهد")
    ]
    
    algorithms = ["BFS", "DFS", "UCS"]
    
    for start, goal in test_cases:
        print("\n" + "="*60)
        print(f"تست: {start} -> {goal}")
        print("="*60)
        
        for algo in algorithms:
            result = perform_search(algo, start, goal)
            print(f"\n{algo} نتیجه: {result}\n")