# 🌿 EcoFacts API — Django REST Project

A simple Django REST API that shares environmental facts and climate initiatives.  
Built as part of an **IBM Skill Project** using Django REST Framework.

## 👨‍💻 Created by
**Abhinav SS (2nd Year CSCF)**

## ⚙️ Features
- Get all environmental facts.
- Get a single fact by ID.
- RESTful endpoints returning JSON data.
- Built using Django REST Framework (DRF).

## 🧠 Endpoints
| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/` | GET | API overview |
| `/facts/` | GET | List all facts |
| `/facts/<id>/` | GET | Get specific fact |

## 🚀 How to Run
1. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```

2. Run migrations  
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. (Optional) Add sample data using Django shell  
   ```bash
   python manage.py shell
   ```
   ```python
   from facts.models import Fact
   Fact.objects.create(title="Amazon Rainforest Loss", description="Over 17% of the Amazon rainforest has been lost in the last 50 years.", year=2023, source="UN Environment")
   Fact.objects.create(title="Coral Reef Decline", description="About 25% of coral reefs have disappeared due to climate change.", year=2022, source="WWF")
   Fact.objects.create(title="Plastic Waste", description="Over 8 million tons of plastic end up in oceans each year.", year=2024, source="National Geographic")
   exit()
   ```

4. Run the server  
   ```bash
   python manage.py runserver
   ```

5. Visit in browser  
   - http://127.0.0.1:8000/facts/
   - http://127.0.0.1:8000/facts/1/
