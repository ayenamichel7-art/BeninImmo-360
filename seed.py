from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models

def seed():
    db = SessionLocal()
    # Check if we already have data
    if db.query(models.Property).count() > 0:
        print("Data already exists.")
        return

    # Add a user (owner)
    owner = models.User(email="contact@beninimmo.com", hashed_password="fakehashedpassword", is_owner=True)
    db.add(owner)
    db.commit()
    db.refresh(owner)

    # Add properties
    p1 = models.Property(
        title="Appartement de luxe à Fidjrossè",
        description="Magnifique appartement avec vue sur mer, 3 chambres, cuisine équipée.",
        price=500.0,
        address="Fidjrossè Calvaire, Cotonou",
        owner_id=owner.id
    )
    p2 = models.Property(
        title="Villa spacieuse à Haie Vive",
        description="Grande villa avec piscine, jardin et garage. Idéal pour expatriés.",
        price=1500.0,
        address="Haie Vive, Cotonou",
        owner_id=owner.id
    )
    p3 = models.Property(
        title="Studio meublé à Akpakpa",
        description="Studio moderne et sécurisé, proche du centre-ville.",
        price=250.0,
        address="Akpakpa, Cotonou",
        owner_id=owner.id
    )

    db.add_all([p1, p2, p3])
    db.commit()

    # Add some photos
    photo1 = models.Photo(url="https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800", property_id=1)
    photo2 = models.Photo(url="https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800", property_id=2)
    photo3 = models.Photo(url="https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800", property_id=3)
    
    db.add_all([photo1, photo2, photo3])
    db.commit()
    
    print("Base de données alimentée avec succès !")
    db.close()

if __name__ == "__main__":
    seed()
