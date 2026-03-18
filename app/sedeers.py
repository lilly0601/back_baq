# import asyncio

# from fastapi import Depends
# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import AsyncSession

# from data_access.db.models.doctor import Doctor
# from data_access.db.models.hospital import Hospital

# from data_access.db.session import get_db
# from data_access.db.session import AsyncSessionLocal


# async def seed_doctors(db: AsyncSession):
#     doctors = ["full_name", "specialization", "hospital_id"]

#     for doctor_name in doctors:
#         result = await db.execute(
#             select(Doctor).where(Doctor.name == doctor_name)
#         )
#         doctors = result.scalar_one_or_none()

#         if not doctors:
#             db.add(Doctor(name=doctor_name))

#     await db.commit()


# async def seed_hospitals(db: AsyncSession):
#     admin_role = (
#         await db.execute(select(Doctor).where(Doctor.name == "admin"))
#     ).scalar_one()

#     user_role = (
#         await db.execute(select(Doctor).where(Doctor.name == "user"))
#     ).scalar_one()

#     users_data = [
#         {
#             "name": "admin@example.com",
#             "city": "admin123",
#             "first_name": "Admin",
#             "last_name": "User",
#             "role_id": admin_role.id,
#         },
#         {
#             "email": "user@example.com",
#             "password": "user123",
#             "first_name": "Regular",
#             "last_name": "User",
#             "role_id": user_role.id,
#         }
#     ]

#     for u in users_data:
#         result = await db.execute(
#             select(User).where(User.email == u["email"])
#         )
#         exists = result.scalar_one_or_none()

#         if not exists:
#             user = User(
#                 email=u["email"],
#                 password_hash=hash_password(u["password"]),
#                 first_name=u["first_name"],
#                 last_name=u["last_name"],
#                 role_id=u["role_id"],
#                 is_verified=True,
#                 is_active=True
#             )
#             db.add(user)

#     await db.commit()


# async def run_seeders(db: AsyncSession):
#     await seed_roles(db)
#     await seed_users(db)

# async def main():
#     async with AsyncSessionLocal() as db:
#         await run_seeders(db)


# if __name__ == "__main__":
#     asyncio.run(main())