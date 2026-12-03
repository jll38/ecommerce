"""Seed the database with realistic mock data.

Run from the backend directory:

    python seed.py

The seed is idempotent: if any products, users or categories already exist it
exits without touching the database.
"""
import random
import secrets
from datetime import datetime, timedelta

from passlib.context import CryptContext

from app.db import create_tables, get_db_session
from app.models.sqlalchemy import (
    Cart,
    Cart_Item,
    Category,
    Order,
    OrderItem,
    Product,
    ProductSize,
    Review,
    User,
)

DEMO_PASSWORD = "Password123!"
SEED = 42

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
rng = random.Random(SEED)

CATEGORIES = {
    "Clothing": "Shirts, outerwear and everyday essentials.",
    "Footwear": "Sneakers, boots and shoes for every occasion.",
    "Accessories": "Wallets, bags, watches and the finishing touches.",
    "Electronics": "Audio, peripherals and desk setup upgrades.",
    "Home": "Kitchen, bedding and living room staples.",
    "Outdoor": "Camps, packs and gear for the backcountry.",
    "Beauty": "Skincare and grooming basics that work.",
    "Sports": "Training gear for the gym and the track.",
}

SIZES = {
    "Clothing": ["XS", "S", "M", "L", "XL"],
    "Footwear": ["7", "8", "9", "10", "11", "12"],
    "Accessories": ["One Size", "S", "M", "L"],
    "Electronics": ["Standard"],
    "Home": ["Standard", "Twin", "Full", "Queen", "King"],
    "Outdoor": ["S", "M", "L"],
    "Beauty": ["30ml", "50ml", "100ml"],
    "Sports": ["S", "M", "L"],
}

# (slug, product_name, price, blurb)
PRODUCTS = {
    "Clothing": [
        ("classic-oxford-shirt", "Classic Oxford Shirt", 49.00,
         "A crisp button-down that works from desk to dinner."),
        ("slim-fit-chinos", "Slim Fit Chinos", 59.00,
         "Tapered cotton chinos with a little stretch for all-day wear."),
        ("merino-crew-sweater", "Merino Crew Sweater", 79.00,
         "Fine-gauge merino that layers flat and never itches."),
        ("linen-summer-dress", "Linen Summer Dress", 68.00,
         "Breathable washed linen with a relaxed, flattering cut."),
        ("denim-trucker-jacket", "Denim Trucker Jacket", 95.00,
         "Mid-weight denim that only gets better with age."),
        ("heavyweight-cotton-tee", "Heavyweight Cotton Tee", 24.00,
         "240gsm combed cotton that holds its shape wash after wash."),
    ],
    "Footwear": [
        ("trail-runner-sneakers", "Trail Runner Sneakers", 110.00,
         "Grippy lugs and a rock plate for technical singletrack."),
        ("leather-derby-shoes", "Leather Derby Shoes", 145.00,
         "Full-grain leather on a cushioned leather sole."),
        ("canvas-slip-ons", "Canvas Slip-Ons", 45.00,
         "Washed canvas with an elastic collar for easy on and off."),
        ("waterproof-hiking-boots", "Waterproof Hiking Boots", 165.00,
         "Waterproof membrane and a Vibram outsole for wet trails."),
        ("retro-court-sneakers", "Retro Court Sneakers", 89.00,
         "Suede overlays and a gum sole, straight from the archives."),
        ("cozy-house-slippers", "Cozy House Slippers", 34.00,
         "Felted wool upper with a supportive cork footbed."),
    ],
    "Accessories": [
        ("leather-bifold-wallet", "Leather Bifold Wallet", 39.00,
         "Slim vegetable-tanned leather with six card slots."),
        ("aviator-sunglasses", "Aviator Sunglasses", 78.00,
         "Polarized lenses in a featherweight metal frame."),
        ("woven-leather-belt", "Woven Leather Belt", 42.00,
         "Hand-woven full-grain leather with a brushed buckle."),
        ("merino-beanie", "Merino Beanie", 28.00,
         "Soft merino rib knit that rolls up small in a pocket."),
        ("canvas-tote-bag", "Canvas Tote Bag", 32.00,
         "16oz canvas with reinforced handles and an inner pocket."),
        ("stainless-steel-watch", "Stainless Steel Watch", 189.00,
         "Sapphire crystal and a 40mm case, water resistant to 100m."),
    ],
    "Electronics": [
        ("wireless-over-ear-headphones", "Wireless Over-Ear Headphones", 199.00,
         "Active noise cancelling with 40 hours of battery life."),
        ("compact-bluetooth-speaker", "Compact Bluetooth Speaker", 79.00,
         "Room-filling sound in a pocket-sized, waterproof shell."),
        ("mechanical-keyboard", "Mechanical Keyboard", 129.00,
         "Hot-swappable switches and per-key RGB on an aluminium deck."),
        ("usb-c-hub-7in1", "7-in-1 USB-C Hub", 49.00,
         "HDMI 4K, 100W passthrough charging and two USB 3.0 ports."),
        ("noise-isolating-earbuds", "Noise-Isolating Earbuds", 89.00,
         "Passive isolation, snug fit and 24 hours with the case."),
        ("smart-led-desk-lamp", "Smart LED Desk Lamp", 59.00,
         "Flicker-free light with app control and a USB-C charger built in."),
    ],
    "Home": [
        ("ceramic-pour-over-kettle", "Ceramic Pour-Over Kettle", 64.00,
         "Gooseneck spout for a slow, even pour every time."),
        ("linen-duvet-cover", "Linen Duvet Cover", 129.00,
         "Stone-washed French linen that gets softer with every cycle."),
        ("stoneware-dinner-set", "Stoneware Dinner Set", 89.00,
         "Reactive-glaze stoneware, dishwasher and microwave safe."),
        ("soy-wax-candle-set", "Soy Wax Candle Set", 36.00,
         "Three 4oz candles: cedar, fig and sea salt."),
        ("memory-foam-pillow", "Memory Foam Pillow", 45.00,
         "Shredded foam fill you can shape to your own sleep position."),
        ("woven-area-rug", "Woven Area Rug", 149.00,
         "Hand-loomed wool in a flat-weave geometric pattern."),
    ],
    "Outdoor": [
        ("ultralight-2p-tent", "Ultralight 2-Person Tent", 249.00,
         "Freestanding 2P shelter that packs down to 1.4kg."),
        ("40l-hiking-backpack", "40L Hiking Backpack", 119.00,
         "Ventilated back panel, rain cover and hip-belt pockets."),
        ("insulated-water-bottle", "Insulated Water Bottle", 32.00,
         "Double-wall steel keeps drinks cold for 24 hours."),
        ("compact-sleeping-bag", "Compact Sleeping Bag", 99.00,
         "30°F down bag that squashes into a fist-sized stuff sack."),
        ("trekking-poles-pair", "Trekking Poles (Pair)", 54.00,
         "Three-section aluminium poles with cork grips."),
        ("solar-charger-20w", "20W Solar Charger", 69.00,
         "Foldable panels that charge a phone in two hours of sun."),
    ],
    "Beauty": [
        ("vitamin-c-serum", "Vitamin C Serum", 42.00,
         "15% stabilised vitamin C to brighten and even skin tone."),
        ("hydrating-face-cream", "Hydrating Face Cream", 38.00,
         "Ceramides and hyaluronic acid for 48-hour moisture."),
        ("charcoal-cleansing-bar", "Charcoal Cleansing Bar", 14.00,
         "Activated charcoal that clears out pores without stripping."),
        ("lavender-body-oil", "Lavender Body Oil", 26.00,
         "Fast-absorbing jojoba oil with a calming lavender finish."),
        ("mineral-sunscreen-spf50", "Mineral Sunscreen SPF 50", 22.00,
         "Zinc-only formula that leaves no white cast."),
        ("rosemary-shampoo", "Rosemary Shampoo", 19.00,
         "Sulphate-free rosemary and mint for a fresh scalp."),
    ],
    "Sports": [
        ("yoga-mat-pro", "Yoga Mat Pro", 48.00,
         "6mm natural rubber with a grip that gets tackier as you sweat."),
        ("adjustable-dumbbell-set", "Adjustable Dumbbell Set", 179.00,
         "One pair that replaces fifteen, from 2.5kg to 24kg."),
        ("resistance-band-kit", "Resistance Band Kit", 29.00,
         "Five loop bands from extra-light to extra-heavy, plus a bag."),
        ("insulated-gym-bottle", "Insulated Gym Bottle", 27.00,
         "600ml steel bottle with a leak-proof sport cap."),
        ("speed-jump-rope", "Speed Jump Rope", 16.00,
         "Ball-bearing handles and a cable that turns fast."),
        ("firm-foam-roller", "Firm Foam Roller", 25.00,
         "High-density EVA grid pattern for deep tissue work."),
    ],
}

USERS = [
    ("Alex", "Morgan", "alex.morgan@example.com"),
    ("Jamie", "Lee", "jamie.lee@example.com"),
    ("Priya", "Shah", "priya.shah@example.com"),
    ("Mateo", "Garcia", "mateo.garcia@example.com"),
    ("Sofia", "Rossi", "sofia.rossi@example.com"),
    ("Noah", "Williams", "noah.williams@example.com"),
    ("Yuki", "Tanaka", "yuki.tanaka@example.com"),
    ("Amara", "Okafor", "amara.okafor@example.com"),
    ("Liam", "Murphy", "liam.murphy@example.com"),
    ("Elena", "Petrova", "elena.petrova@example.com"),
    ("Omar", "Haddad", "omar.haddad@example.com"),
    ("Grace", "Kim", "grace.kim@example.com"),
]

REVIEW_TEXTS = [
    "Exactly as described and shipped fast. Would happily buy again.",
    "Good quality for the price, though the fit runs slightly small.",
    "This has become part of my daily routine. Really pleased.",
    "Solid build and looks even better in person.",
    "Works well but took a couple of days to get used to.",
    "Third one I've owned — the consistency is what keeps me coming back.",
    "Packaging was thoughtful and the product itself feels premium.",
    "Held up great after a month of heavy use.",
    "Nice, but I expected a bit more for the price.",
    "Customer service sorted a small issue within a day. Impressed.",
    "The colour is slightly darker than the photos, still lovely.",
    "Lightweight and comfortable — perfect for travel.",
    "Did the job on a week-long trip without any complaints.",
    "A little stiff at first, softened up nicely after a week.",
    "Great gift. The recipient was genuinely happy with it.",
    "Battery life matches the listing, maybe even beats it.",
    "I've washed it a dozen times and it still looks new.",
    "Simple, well made, no unnecessary frills.",
    "Second purchase from this brand and the quality is consistent.",
    "Returning it — sizing was off for me, otherwise fine.",
]

RATINGS = [5, 5, 5, 4, 4, 4, 4, 3, 3, 2]


# Seed steps


def seed_categories(db) -> dict:
    categories = {}
    for name, description in CATEGORIES.items():
        category = Category(name=name, description=description)
        db.add(category)
        categories[name] = category
    db.flush()
    return categories


def seed_users(db) -> list:
    users = []
    for first_name, last_name, email in USERS:
        user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            hashed_password=pwd_context.hash(DEMO_PASSWORD),
            salt=secrets.token_hex(16),
            is_active=True,
            email_verified=True,
        )
        db.add(user)
        users.append(user)
    db.flush()
    return users


def seed_products(db, categories: dict) -> list:
    products = []
    for category_name, entries in PRODUCTS.items():
        category = categories[category_name]
        for slug, name, price, blurb in entries:
            product = Product(
                slug=slug,
                product_type=category_name,
                product_name=name,
                price=price,
                sale_price=round(price * rng.uniform(0.7, 0.9), 2)
                if rng.random() < 0.33
                else None,
                blurb=blurb,
                description=(
                    f"{blurb} The {name} is built from materials we'd be happy "
                    f"to use ourselves, with the kind of detail you only notice "
                    f"after weeks of everyday use. Backed by a 30-day "
                    f"satisfaction guarantee and free returns within the US."
                ),
                image_url=f"https://picsum.photos/seed/{slug}/600/400",
            )
            product.categories.append(category)
            # A second category for a handful of items, so the join table
            # gets some many-to-many love.
            if rng.random() < 0.25:
                other = categories[rng.choice(list(CATEGORIES))]
                if other is not category:
                    product.categories.append(other)
            db.add(product)
            products.append(product)

            size_options = SIZES[category_name]
            for size in rng.sample(
                size_options, k=rng.randint(1, min(4, len(size_options)))
            ):
                db.add(
                    ProductSize(
                        product=product,
                        size=size,
                        stock_quantity=rng.choice(
                            [0, 5, 8, 12, 20, 35, 50, 75, 100, 120]
                        ),
                    )
                )
    db.flush()
    return products


def seed_reviews(db, users: list, products: list) -> None:
    for product in products:
        for _ in range(rng.randint(2, 4)):
            author = rng.choice(users)
            db.add(
                Review(
                    product=product,
                    author=author,
                    content=rng.choice(REVIEW_TEXTS),
                    rating=rng.choice(RATINGS),
                )
            )


def seed_carts(db, users: list, products: list) -> None:
    for user in users:
        cart = Cart(user=user)
        db.add(cart)
        db.flush()
        for product in rng.sample(products, k=rng.randint(1, 4)):
            size = rng.choice(product.sizes)
            db.add(
                Cart_Item(
                    cart=cart,
                    product_id=product.id,
                    product_size=size,
                    quantity=rng.randint(1, 3),
                    price=product.sale_price or product.price,
                )
            )


def seed_orders(db, users: list, products: list) -> None:
    now = datetime.utcnow()
    for _ in range(30):
        order = Order(
            user=rng.choice(users),
            created_at=now - timedelta(
                days=rng.randint(0, 180), hours=rng.randint(0, 23)
            ),
        )
        db.add(order)
        db.flush()
        for product in rng.sample(products, k=rng.randint(1, 5)):
            db.add(
                OrderItem(
                    order=order,
                    product=product,
                    quantity=rng.randint(1, 3),
                )
            )


# Entry point


def main() -> None:
    create_tables()
    db = get_db_session()
    try:
        existing = {
            "products": db.query(Product).count(),
            "users": db.query(User).count(),
            "categories": db.query(Category).count(),
        }
        if any(existing.values()):
            print(
                "Database already seeded "
                f"({existing['products']} products, {existing['users']} users, "
                f"{existing['categories']} categories) — nothing to do."
            )
            return

        categories = seed_categories(db)
        users = seed_users(db)
        products = seed_products(db, categories)
        seed_reviews(db, users, products)
        seed_carts(db, users, products)
        seed_orders(db, users, products)

        db.commit()

        print("Seed complete:")
        print(f"  categories:       {db.query(Category).count()}")
        print(f"  products:         {db.query(Product).count()}")
        print(f"  product sizes:    {db.query(ProductSize).count()}")
        print(f"  users:            {db.query(User).count()}")
        print(f"  reviews:          {db.query(Review).count()}")
        print(f"  carts:            {db.query(Cart).count()}")
        print(f"  cart items:       {db.query(Cart_Item).count()}")
        print(f"  orders:           {db.query(Order).count()}")
        print(f"  order items:      {db.query(OrderItem).count()}")
        print(f"\nDemo login — any of the seeded emails / {DEMO_PASSWORD}")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
