import torch
import torch.nn as nn
from torchvision import models, transforms
import cv2
from PIL import Image

# 1. Load the Model (Must match your saved .pth file)
model = models.mobilenet_v2()
model.classifier[1] = nn.Linear(model.last_channel, 4) 
model.load_state_dict(torch.load("synthetic_waste_model.pth"))
model.eval()

labels = ['Metal', 'Organic', 'Paper', 'Plastic']

# 2. Pre-processing
tx = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

cap = cv2.VideoCapture(0)
prediction = "Waiting for trigger..."

print("Camera Started!")
print("Controls: Press 'S' to Scan | Press 'Q' to Quit")

while True:
    ret, frame = cap.read()
    if not ret: break

    # Check for key presses
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'): # SCAN TRIGGER
        # Convert and Predict
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(img)
        input_tensor = tx(pil_img).unsqueeze(0) 

        with torch.no_grad():
            output = model(input_tensor)
            index = torch.argmax(output).item()
            prediction = labels[index]
            print(f"Scanned: {prediction}")

    elif key == ord('q'): # QUIT TRIGGER
        print("Closing application...")
        break

    # Visual Feedback on Screen
    cv2.putText(frame, f"Result: {prediction}", (10, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, "Press 'S' to Scan, 'Q' to Quit", (10, 450), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    
    cv2.imshow("Smart Bin V2 - Manual Control", frame)

cap.release()
cv2.destroyAllWindows()