import sys

score = 0

# ===================== Sual 1 =====================
print("\nSual 1 — Loop & Condition")
nums = [1, 2, 3, 4]
count = 0
for n in nums:
    if n % 2 == 0:
        count += 1
    else:
        count += 2
ans1 = input("Neçə ədəd çap olunacaq? (A:4 B:5 C:6 D:7): ").strip().upper()
if ans1 == 'C':
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: C")

# ===================== Sual 2 =====================
print("\nSual 2 — List & Slicing")
lst = [10, 20, 30, 40, 50]
result = lst[1:4:2]
ans2 = input("result nə olacaq? (A:[20,30,40] B:[20,40] C:[20,30] D:[10,30,50]): ").strip().upper()
if ans2 == 'B':
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: B")

# ===================== Sual 3 =====================
print("\nSual 3 — String & Logic")
s = "Python"
if "y" in s and not "P" in s:
    correct3 = "Yes"
else:
    correct3 = "No"
ans3 = input("Nəticə nə olacaq? (A:Yes B:No): ").strip().upper()
if ans3 == 'B':
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: B")

# ===================== Sual 4 =====================
print("\nSual 4 — Nested Loops / Sum")
total = 0
for i in range(1, 4):
    for j in range(1, i+1):
        total += j
ans4 = input("Nəticə nə olacaq? (A:6 B:7 C:9 D:10): ").strip().upper()
if ans4 == 'D':
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: D")

# ===================== Sual 5 =====================
print("\nSual 5 — Code Fill")
ans5 = input("Boşluğu doldur: for i in ___(1, 6): (range/6): ").strip().lower()
if ans5 == 'range':
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: range")

# ===================== Sual 6 =====================
print("\nSual 6 — Multiple Select (bir neçə cavab) — vergül ilə yaz, məsəl: A,C")
ans6 = input("Hansı Python-da True hesab olunur? (A:1 B:0 C:'Hello' D:'' E:[] F:[1]): ").strip().upper().replace(' ','')
correct6 = set(['A','C','F'])
user6 = set(ans6.split(','))
if user6 == correct6:
    print("Doğru! ✅")
    score += 1
else:
    print("Səhv ❌. Düzgün cavab: A,C,F")

# ===================== Nəticə =====================
print(f"\nİmtahan bitdi! Sənin balın: {score}/6")
if score == 6:
    print("Mükəmməl! 🌟")
elif score >= 4:
    print("Yaxşı! Daha çox məşq et.")
else:
    print("Daha çox məşq lazımdır.")

sys.exit()
