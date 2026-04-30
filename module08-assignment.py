# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Service categories
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 220,
    "Cloud Services": 200,
    "IT Consulting": 120
}

# TODO 2: Customer dictionaries
customer1 = {
    "company_name": "ABC Corp",
    "contact_person": "John Smith",
    "email": "john@abccorp.com",
    "phone": "555-1234"
}

customer2 = {
    "company_name": "TechNova",
    "contact_person": "Sarah Lee",
    "email": "sarah@technova.com",
    "phone": "555-5678"
}

customer3 = {
    "company_name": "Green Solutions",
    "contact_person": "Michael Brown",
    "email": "michael@greensolutions.com",
    "phone": "555-8765"
}

customer4 = {
    "company_name": "Future Systems",
    "contact_person": "Emily Davis",
    "email": "emily@futuresystems.com",
    "phone": "555-4321"
}

# TODO 3: Master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)

for cid, info in customers.items():
    print(cid, info)

# TODO 5: Lookups
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print("\nCustomer Lookups:")
print("-" * 60)

print("C002 Info:", c002_info)
print("C003 Contact:", c003_contact)
print("C999 Lookup:", c999_info)

# TODO 6: Update info
customers["C001"]["phone"] = "555-9999"
customers["C002"]["industry"] = "Technology"

print("\nUpdating Customer Information:")
print("-" * 60)
print(customers["C001"])
print(customers["C002"])

# TODO 7: Project dictionaries
projects = {
    "C001": [
        {"name": "Website Redesign", "service": "Web Development", "hours": 120, "budget": 18000},
        {"name": "Security Audit", "service": "Cybersecurity", "hours": 40, "budget": 8800}
    ],
    "C002": [
        {"name": "Data Dashboard", "service": "Data Analysis", "hours": 60, "budget": 10500}
    ],
    "C003": [
        {"name": "Cloud Migration", "service": "Cloud Services", "hours": 90, "budget": 18000}
    ],
    "C004": [
        {"name": "IT Strategy Planning", "service": "IT Consulting", "hours": 50, "budget": 6000}
    ]
}

print("\nProject Information:")
print("-" * 60)

for cid, plist in projects.items():
    print(cid, plist)

# TODO 8: Cost calculations
print("\nProject Cost Calculations:")
print("-" * 60)

for cid, plist in projects.items():
    for p in plist:
        rate = services[p["service"]]
        cost = rate * p["hours"]
        print(p["name"], "Cost:", cost)

# TODO 9: Dictionary methods
print("\nCustomer Statistics:")
print("-" * 60)

print("Customer IDs:", customers.keys())

companies = [c["company_name"] for c in customers.values()]
print("Companies:", companies)

print("Total Customers:", len(customers))

# TODO 10: Service usage
service_counts = {}

for plist in projects.values():
    for p in plist:
        service = p["service"]
        service_counts[service] = service_counts.get(service, 0) + 1

print("\nService Usage Analysis:")
print("-" * 60)
print(service_counts)

# TODO 11: Financial aggregations
all_hours = []
all_budgets = []
project_names = {}

for plist in projects.values():
    for p in plist:
        all_hours.append(p["hours"])
        all_budgets.append(p["budget"])
        project_names[p["budget"]] = p["name"]

total_hours = sum(all_hours)
total_budget = sum(all_budgets)
avg_budget = total_budget / len(all_budgets)

max_budget = max(all_budgets)
min_budget = min(all_budgets)

print("\nFinancial Summary:")
print("-" * 60)

print("Total Hours:", total_hours)
print("Total Budget:", total_budget)
print("Average Budget:", avg_budget)
print("Most Expensive Project:", project_names[max_budget])
print("Least Expensive Project:", project_names[min_budget])

# TODO 12: Customer summary report
print("\nCustomer Summary Report:")
print("-" * 60)

for cid, info in customers.items():
    plist = projects.get(cid, [])
    total_h = sum(p["hours"] for p in plist)
    total_b = sum(p["budget"] for p in plist)

    print(info["company_name"])
    print("Projects:", len(plist))
    print("Total Hours:", total_h)
    print("Total Budget:", total_b)
    print()

# TODO 13: Rate adjustments
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\nAdjusted Service Rates:")
print("-" * 60)
print(adjusted_rates)

# TODO 14: Active customers
active_customers = {cid: customers[cid] for cid in customers if projects.get(cid)}

print("\nActive Customers:")
print("-" * 60)
print(active_customers)

# TODO 15: Customer budget totals
customer_budgets = {
    cid: sum(p["budget"] for p in plist)
    for cid, plist in projects.items()
}

print("\nCustomer Budget Totals:")
print("-" * 60)
print(customer_budgets)

# TODO 16: Service tiers
service_tiers = {
    s: ("Premium" if r >= 200 else "Standard" if r >= 100 else "Basic")
    for s, r in services.items()
}

print("\nService Pricing Tiers:")
print("-" * 60)
print(service_tiers)

# TODO 17: Validation function
def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]
    for field in required:
        if field not in customer_dict:
            return False
    return True

print("\nCustomer Validation:")
print("-" * 60)

for cid, info in customers.items():
    print(cid, validate_customer(info))

# TODO 18: Project status tracking
statuses = ["active", "completed", "pending"]

status_counts = {"active":0, "completed":0, "pending":0}

i = 0
for plist in projects.values():
    for p in plist:
        status = statuses[i % 3]
        p["status"] = status
        status_counts[status] += 1
        i += 1

print("\nProject Status Summary:")
print("-" * 60)
print(status_counts)

# TODO 19: Budget analysis function
def analyze_customer_budgets(projects_dict):

    results = {}

    for cid, plist in projects_dict.items():

        budgets = [p["budget"] for p in plist]

        if budgets:
            total = sum(budgets)
            count = len(budgets)
            avg = total / count
        else:
            total = avg = count = 0

        results[cid] = {
            "total": total,
            "average": avg,
            "count": count
        }

    return results

print("\nDetailed Budget Analysis:")
print("-" * 60)

print(analyze_customer_budgets(projects))

# TODO 20: Service recommendation
def recommend_services(customer_id, customers, projects, services):

    used = set()

    for p in projects.get(customer_id, []):
        used.add(p["service"])

    recommendations = []

    for s in services:
        if s not in used:
            recommendations.append(s)

    return recommendations

print("\nService Recommendations:")
print("-" * 60)

for cid in customers:
    print(cid, recommend_services(cid, customers, projects, services))