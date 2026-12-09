import torch
import torch.nn as nn
from torchvision import datasets, models, transforms

# 1. Prepare the data
tx = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

data = datasets.ImageFolder('dataset', transform=tx)
loader = torch.utils.data.DataLoader(data, batch_size=16, shuffle=True)

# 2. Setup the "Laptop-Friendly" Brain
model = models.mobilenet_v2(weights='DEFAULT')
model.classifier[1] = nn.Linear(model.last_channel, 4) # 4 classes!

# 3. Training Loop
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss()

print("Training the synthetic brain...")
model.train()
for epoch in range(3): # 3 rounds is enough for simple synthetic data
    for imgs, labels in loader:
        optimizer.zero_grad()
        loss = criterion(model(imgs), labels)
        loss.backward()
        optimizer.step()
    print(f"Epoch {epoch+1} complete")

# 4. Save the result
torch.save(model.state_dict(), "synthetic_waste_model.pth")
print("Saved: synthetic_waste_model.pth")