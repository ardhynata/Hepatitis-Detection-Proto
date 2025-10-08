import roboflow
rf = roboflow.Roboflow(api_key="qKUfR8t6QI2opNfSLC3G")

project = rf.workspace().project("urine-color-m6yhm")
version = project.version("1")
model = version.model

# For a local image
prediction = model.predict("Test/urine/tea-like.jpeg")
print("")
data = prediction.json()

# Check if there are predictions
if data.get("predictions"):
    # Get the highest confidence
    max_confidence = max(p["confidence"] for p in data["predictions"])
    top = max(p["top"] for p in data["predictions"])
    
    if top == "normal":
        print("Urine terlihat sehat. Confidence score:", max_confidence)
    elif top == "tea-like":
        print("Warna urine terdeteksi tidak normal - risiko hepatitis. Confidence score:", max_confidence) 

