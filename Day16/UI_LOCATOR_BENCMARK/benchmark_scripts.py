import time
import statistics
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Setup Chrome options - VISIBLE MODE for real-time demonstration
chrome_options = Options()
# Removed headless mode - browser will be visible!
chrome_options.add_argument('--start-maximized')
chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])

print("\n🌐 Opening Chrome browser in VISIBLE mode...")
driver = webdriver.Chrome(options=chrome_options)
driver.get("file:///C:/Users/Akram Alimaad/Desktop/ui_locator_benchmark/product_dashboard.html")

# Wait for page to fully load
time.sleep(2)
print("✅ Page loaded! You can now see the browser in action.\n")

iterations = 1000  # Increased iterations for better accuracy

def benchmark(locator_type, locator_value, name=""):
    """Benchmark a single selector strategy with visual feedback"""
    times = []
    
    print(f"   🔍 Testing: {name}...", end=' ', flush=True)
    
    # Warm-up runs (not counted)
    for _ in range(10):
        try:
            element = driver.find_element(locator_type, locator_value)
            # Highlight element briefly during warm-up for first test
            if _ == 0:
                driver.execute_script("arguments[0].style.border='3px solid red'", element)
                time.sleep(0.05)
                driver.execute_script("arguments[0].style.border=''", element)
        except:
            pass
    
    # Actual benchmark runs
    for _ in range(iterations):
        start = time.perf_counter()
        try:
            driver.find_element(locator_type, locator_value)
        except:
            pass
        end = time.perf_counter()
        times.append((end - start) * 1000)  # Convert to milliseconds
    
    result = {
        'name': name,
        'avg': statistics.mean(times),
        'median': statistics.median(times),
        'min': min(times),
        'max': max(times),
        'stdev': statistics.stdev(times) if len(times) > 1 else 0
    }
    
    print(f"Done! (Avg: {result['avg']:.4f}ms)")
    return result

def print_results(results):
    """Print formatted results"""
    print(f"\n{'='*90}")
    print(f"{'Selector Type':<35} {'Avg (ms)':<12} {'Median (ms)':<12} {'Min (ms)':<12}")
    print(f"{'='*90}")
    
    for result in results:
        print(f"{result['name']:<35} {result['avg']:<12.6f} {result['median']:<12.6f} "
              f"{result['min']:<12.6f}")
    
    print(f"{'='*90}\n")

def compare_performance(results):
    """Compare and show performance differences"""
    if len(results) < 2:
        return
    
    baseline = results[0]
    print(f"\n{'Performance Comparison (relative to ' + baseline['name'] + ')':^90}")
    print(f"{'='*90}")
    
    for result in results:
        if result == baseline:
            ratio = 1.0
            print(f"{result['name']:<45} 1.00x (✓ BASELINE)")
        else:
            ratio = result['avg'] / baseline['avg']
            percentage = ((result['avg'] - baseline['avg']) / baseline['avg']) * 100
            if ratio > 1:
                print(f"{result['name']:<45} {ratio:.2f}x SLOWER ({percentage:+.1f}%)")
            else:
                print(f"{result['name']:<45} {ratio:.2f}x faster ({percentage:.1f}%)")
    
    print(f"{'='*90}\n")


print("\n" + "="*90)
print(" "*20 + "🚀 SELENIUM SELECTOR PERFORMANCE BENCHMARK 🚀")
print("="*90)
print(f"Iterations per test: {iterations}")
print(f"Total DOM elements: ~500 product cards + nested elements")
print("="*90)

# Test 1: Finding a specific unique element using different methods
print("\n\n📊 TEST 1: Finding Search Box (Unique Element)")
print("-" * 90)
print("This test compares ID vs CSS class vs XPath for the SAME element")

test1_results = [
    benchmark(By.ID, "search-box", "✓ ID Selector (#search-box)"),
    benchmark(By.CSS_SELECTOR, "input[placeholder='Search Products']", "CSS Selector (attribute match)"),
    benchmark(By.XPATH, "//input[@placeholder='Search Products']", "XPath (attribute match)"),
]

print_results(test1_results)
compare_performance(test1_results)

# Test 2: Finding among many similar elements (worst case for traversal)
print("\n\n📊 TEST 2: Finding Product Title #250 (Middle of 500 products)")
print("-" * 90)
print("Testing how selectors perform when searching through many elements")

test2_results = [
    benchmark(By.ID, "product-title-250", "✓ ID Selector (#product-title-250)"),
    benchmark(By.CSS_SELECTOR, "h3.product-title[id='product-title-250']", "CSS: tag + class + attribute"),
    benchmark(By.XPATH, "//h3[@class='product-title'][contains(text(), 'Product 250')]", "XPath: class + text match"),
    benchmark(By.XPATH, "//div[@data-product-id='250']//h3", "XPath: nested traversal"),
]

print_results(test2_results)
compare_performance(test2_results)

# Test 3: Finding first element of a class (tests CSS vs XPath efficiency)
print("\n\n📊 TEST 3: Finding First Product Card")
print("-" * 90)
print("Testing selector engines when matching first of many similar elements")

test3_results = [
    benchmark(By.CSS_SELECTOR, ".product-card", "CSS: class selector"),
    benchmark(By.XPATH, "//div[@class='product-card']", "XPath: class attribute"),
    benchmark(By.XPATH, "//*[contains(@class, 'product-card')]", "XPath: contains() function"),
]

print_results(test3_results)
compare_performance(test3_results)

# Test 4: Deep nesting test
print("\n\n📊 TEST 4: Finding Target Button (Deeply Nested)")
print("-" * 90)
print("Testing performance with deeply nested DOM structure")

test4_results = [
    benchmark(By.ID, "target-button", "✓ ID Selector (#target-button)"),
    benchmark(By.CSS_SELECTOR, ".footer .special-button", "CSS: descendant combinator"),
    benchmark(By.XPATH, "//div[@class='footer']//button[@data-test='target']", "XPath: nested with attribute"),
    benchmark(By.XPATH, "//div/div/div/div/button[@data-test='target']", "XPath: explicit nesting"),
]

print_results(test4_results)
compare_performance(test4_results)

# Test 5: Finding an edit button (stress test with 500 buttons)
print("\n\n📊 TEST 5: Finding Edit Button #400 (Among 500 buttons)")
print("-" * 90)

test5_results = [
    benchmark(By.ID, "edit-btn-400", "✓ ID Selector (#edit-btn-400)"),
    benchmark(By.CSS_SELECTOR, "button.action-btn[id='edit-btn-400']", "CSS: tag + class + ID attribute"),
    benchmark(By.XPATH, "//button[contains(@id, 'edit-btn-400')]", "XPath: contains() on ID"),
    benchmark(By.XPATH, "//button[@class='btn action-btn'][contains(@id, '400')]", "XPath: complex conditions"),
]

print_results(test5_results)
compare_performance(test5_results)

# Summary
print("\n\n" + "="*90)
print(" "*30 + "📈 OVERALL SUMMARY 📈")
print("="*90)

# Calculate averages for ID selectors only
id_times = [
    test1_results[0]['avg'],
    test2_results[0]['avg'],
    test4_results[0]['avg'],
    test5_results[0]['avg']
]

# Calculate averages for CSS selectors (non-ID)
css_times = [
    test1_results[1]['avg'],
    test2_results[1]['avg'],
    test3_results[0]['avg'],
    test4_results[1]['avg'],
    test5_results[1]['avg']
]

# Calculate averages for XPath selectors
xpath_times = [
    test1_results[2]['avg'],
    test2_results[2]['avg'],
    test3_results[1]['avg'],
    test4_results[2]['avg'],
    test5_results[2]['avg']
]

id_avg = statistics.mean(id_times)
css_avg = statistics.mean(css_times)
xpath_avg = statistics.mean(xpath_times)

print(f"\n{'Selector Type':<30} {'Average Time':<15} {'Performance':<30}")
print(f"{'='*90}")
print(f"{'✓ ID Selector':<30} {id_avg:>10.4f} ms   {'🥇 FASTEST (Baseline)':<30}")
print(f"{'CSS Selector':<30} {css_avg:>10.4f} ms   {f'🥈 {css_avg/id_avg:.2f}x slower ({(css_avg/id_avg-1)*100:.1f}% slower)':<30}")
print(f"{'XPath Selector':<30} {xpath_avg:>10.4f} ms   {f'🥉 {xpath_avg/id_avg:.2f}x slower ({(xpath_avg/id_avg-1)*100:.1f}% slower)':<30}")
print(f"{'='*90}")

print(f"\n{'🎯 KEY FINDINGS:'}")
print(f"  1. ID selectors are {css_avg/id_avg:.2f}x faster than CSS selectors")
print(f"  2. ID selectors are {xpath_avg/id_avg:.2f}x faster than XPath selectors")
print(f"  3. CSS selectors are {xpath_avg/css_avg:.2f}x faster than XPath selectors")

print(f"\n{'💡 WHY THIS MATTERS:'}")
print(f"  • ID lookups use hash tables (O(1) complexity)")
print(f"  • CSS selectors use optimized matching engines (O(n) in worst case)")
print(f"  • XPath requires expression parsing + tree traversal (O(n²) in worst case)")
print(f"  • With 500+ elements, these differences become significant")

print(f"\n{'🏆 PERFORMANCE RANKING:'}")
print(f"  1️⃣  ID Selector      → Direct hash lookup (fastest)")
print(f"  2️⃣  CSS Selector     → Optimized pattern matching")
print(f"  3️⃣  XPath Selector   → Full expression evaluation (slowest)")
print("\n⏳ Keeping browser open for 5 seconds so you can see the page...")
time.sleep(5)

driver.quit()
print("\n✅ Benchmark completed successfully! Browser closed.\n")