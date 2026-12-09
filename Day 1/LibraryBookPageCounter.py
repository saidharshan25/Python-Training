pages = list(map(int, input("Enter page counts: ").split()))
for page in pages:
    if page > 300:
        print(page, end=" ")