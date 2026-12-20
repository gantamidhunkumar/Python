phish_words = ["urgent","verify account","click here","password","suspended","act now","confirm your identity", "winner"]

email = input("Paste email text: ").lower()

hits = [w for w in phish_words if w in email]

print("keywords found:", hits)
print("Count:", len(hits))

if len(hits) >= 3:
    print ("Risk: HIGH - likely phishing")
elif len(hits) >= 1:
    print("RISK: MEMDIUM - be careful")
else:
    print("RISK LOW")        