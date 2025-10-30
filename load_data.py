# load_data.py (Corrected Version)
import os
import django
import sys

# --- Setup Django Environment ---
print("Setting up Django environment...")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_detection.settings')
django.setup()
# --- End Setup ---

from detection.models import Country, DietaryRecommendation

# ==============================================================================
# --- 1. COUNTRY DATA ---
# ==============================================================================
COUNTRY_LIST = [
    {'name': 'India (North)', 'code': 'IN-NO', 'common_foods': 'Roti, Chapati, Dal, Naan, Vegetable Curries'},
    {'name': 'India (South)', 'code': 'IN-SO', 'common_foods': 'Rice, Dosa, Idli, Sambar, Rasam, Curd Rice'},
    {'name': 'USA', 'code': 'US', 'common_foods': 'Bread, Salads, Chicken, Beef, Potatoes'},
    {'name': 'UK', 'code': 'UK', 'common_foods': 'Potatoes, Bread, Fish and Chips, Sandwiches'},
    {'name': 'Canada', 'code': 'CA', 'common_foods': 'Poutine, Maple Syrup, Salmon, Bread'},
    {'name': 'Australia', 'code': 'AU', 'common_foods': 'Vegemite, Meat Pies, Seafood, BBQ'},
    {'name': 'Germany', 'code': 'DE', 'common_foods': 'Sausages, Bread, Potatoes, Sauerkraut'},
    {'name': 'France', 'code': 'FR', 'common_foods': 'Baguette, Cheese, Wine, Pastries'},
    {'name': 'Japan', 'code': 'JP', 'common_foods': 'Rice, Miso Soup, Fish, Tofu, Noodles'},
    {'name': 'China', 'code': 'CN', 'common_foods': 'Rice, Noodles, Tofu, Vegetables, Dumplings'},
    {'name': 'Brazil', 'code': 'BR', 'common_foods': 'Rice, Beans, Feijoada, Churrasco'},
    {'name': 'Mexico', 'code': 'MX', 'common_foods': 'Tortillas, Beans, Tacos, Avocados'},
    {'name': 'Italy', 'code': 'IT', 'common_foods': 'Pasta, Pizza, Olive Oil, Tomatoes'},
    {'name': 'Spain', 'code': 'ES', 'common_foods': 'Paella, Tapas, Olive Oil, Jamón'},
    {'name': 'Russia', 'code': 'RU', 'common_foods': 'Borscht, Pelmeni, Bread, Potatoes'},
    {'name': 'South Africa', 'code': 'ZA', 'common_foods': 'Pap, Boerewors, Biltong, Braai'},
    {'name': 'Nigeria', 'code': 'NG', 'common_foods': 'Jollof Rice, Yams, Fufu, Plantains'},
    {'name': 'Egypt', 'code': 'EG', 'common_foods': 'Ful Medames, Koshari, Aish Baladi (Bread)'},
    {'name': 'Saudi Arabia', 'code': 'SA', 'common_foods': 'Kabsa, Dates, Flatbread (Khubz)'},
    {'name': 'Pakistan', 'code': 'PK', 'common_foods': 'Roti, Rice, Dal, Biryani, Kebabs'},
    {'name': 'Bangladesh', 'code': 'BD', 'common_foods': 'Rice, Fish Curry (Macher Jhol), Dal'},
    {'name': 'Indonesia', 'code': 'ID', 'common_foods': 'Nasi Goreng (Fried Rice), Tofu, Tempeh'},
    {'name': 'Argentina', 'code': 'AR', 'common_foods': 'Asado (BBQ Beef), Empanadas, Maté'},
]

# ==============================================================================
# --- 2. DIET PLANS ---
# ==============================================================================
#
# This now ONLY contains DEFAULT, IN-NO, and IN-SO.
# All other countries from the list above will use the DEFAULT plan.
#
DIET_DATA = {
    # --- DEFAULT PLANS ---
    'DEFAULT': {
        'no_dr': {
            'general_advice': 'Maintain a healthy lifestyle and balanced diet. Monitor blood sugar regularly.',
            'morning_foods': 'Whole grain breakfast (oats, whole wheat toast), eggs, milk, fruits.',
            'midday_foods': 'Balanced meal with lean protein (chicken/fish/beans), vegetables, and whole grains (quinoa/brown rice).',
            'evening_foods': 'Lighter meal, similar to lunch but smaller portion. Grilled fish or chicken with salad.',
            'snack_foods': 'Fruits, nuts, seeds, yogurt.',
            'foods_to_avoid': 'Excessive sugary drinks, processed junk food.',
            'eye_exercises': 'Standard eye exercises: 20-20-20 rule (look 20ft away for 20s every 20min).',
            'eye_care_recommendations': 'Annual eye checkup. Wear sunglasses outdoors.'
        },
        'mild': {
            'general_advice': 'Focus on low-glycemic foods. Increase intake of leafy greens and fiber. Control carbohydrate portions.',
            'morning_foods': 'Oats, whole grain toast with avocado or eggs, berries.',
            'midday_foods': 'Brown rice or quinoa, large portion of green vegetables, lentils, fish or chicken breast.',
            'evening_foods': 'Vegetable soup, grilled fish/tofu, quinoa with steamed vegetables.',
            'snack_foods': 'Apple, almonds, walnuts, roasted chickpeas.',
            'foods_to_avoid': 'White bread, white rice, sugary cereals, fruit juices, deep-fried snacks.',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Annual eye exam. Control blood sugar and blood pressure strictly.'
        },
        'moderate': {
            'general_advice': 'Maintain balanced meals with controlled carbohydrates. Strict blood sugar control is essential.',
            'morning_foods': 'Oats with chia seeds, Greek yogurt, boiled eggs, berries, whole grain toast, peanut butter.',
            'midday_foods': 'Baked fish, grilled tofu, steamed broccoli, large salad, sweet potato.',
            'evening_foods': 'Baked fish, grilled tofu, steamed broccoli, large salad, sweet potato.',
            'snack_foods': 'Almonds, walnuts, roasted chickpeas, carrot sticks, low fat yogurt, dark chocolate (70%+).',
            'foods_to_avoid': 'Sugary foods, fried snacks, high sodium items, processed foods, excessive red meat.',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Eye exams every six months, control blood sugar, exercise for circulation, avoid smoking.'
        },
        'severe': {
            'general_advice': 'Strict dietary control is critical. Consult a nutritionist. Focus on foods rich in antioxidants and omega-3s.',
            'morning_foods': 'Steel-cut oats with flaxseeds, egg whites, berries, unsweetened almond milk.',
            'midday_foods': 'Large green salad with grilled chicken/tofu, quinoa, lentil soup, steamed spinach.',
            'evening_foods': 'Baked fish (salmon, mackerel), steamed asparagus, small portion of brown rice.',
            'snack_foods': 'Walnuts, almonds, handful of berries, cucumber slices.',
            'foods_to_avoid': 'All processed foods, all sugary drinks, white carbohydrates, red meat, high-fat dairy.',
            'eye_exercises': 'Gentle eye rolling and palming. Avoid straining.',
            'eye_care_recommendations': 'Immediate consultation with a retina specialist. Frequent checkups (every 3-4 months).'
        },
        'proliferative': {
            'general_advice': 'This is a critical stage. Medical treatment is primary. Diet must be extremely strict to support treatment.',
            'morning_foods': 'Vegetable smoothie with protein, scrambled egg whites.',
            'midday_foods': 'Clear vegetable soup, large portion of steamed or sauteed greens (spinach, kale), grilled fish.',
            'evening_foods': 'Lentil soup, tofu with vegetables, avoid heavy carbs.',
            'snack_foods': 'Small handful of walnuts, avocado slices.',
            'foods_to_avoid': 'All sugars, all fried food, most processed foods, high-sodium foods, alcohol, red meat.',
            'eye_exercises': 'Rest your eyes. Palming. Avoid any exercises that strain the eye.',
            'eye_care_recommendations': 'Under active treatment from a specialist. Diet is supportive, not curative.'
        }
    },
    
    # --- India (North) ('IN-NO') PLANS ---
    'IN-NO': {
        'no_dr': {
            'general_advice': 'Maintain a healthy lifestyle and balanced diet. Monitor blood sugar regularly.',
            'morning_foods': 'Ragi porridge, whole wheat toast, eggs, milk, fruits.',
            'midday_foods': 'Balanced meal with chapati/roti, dal, sabzi (vegetables), salad, and curd (yogurt).',
            'evening_foods': 'Lighter meal, grilled paneer, dal, or chicken with one roti and salad.',
            'snack_foods': 'Fruits (guava, apple), nuts (almonds), roasted chana (chickpeas).',
            'foods_to_avoid': 'Excessive sugary drinks (lassi, rooh afza), processed junk food, samosa, jalebi.',
            'eye_exercises': 'Standard eye exercises: 20-20-20 rule.',
            'eye_care_recommendations': 'Annual eye checkup. Wear sunglasses outdoors.'
        },
        'mild': {
            'general_advice': 'Focus on low-glycemic foods. Increase intake of leafy greens (saag) and fiber. Control carb portions (roti, rice).',
            'morning_foods': 'Oats, ragi porridge, whole wheat toast with eggs, papaya, berries.',
            'midday_foods': 'Millet roti or brown rice, large portion of green vegetables (saag, bhindi), dal (lentils), fish or chicken curry.',
            'evening_foods': 'Vegetable soup (dal shorba), grilled fish/paneer, quinoa or dalia.',
            'snack_foods': 'Apple, guava, almonds, walnuts, roasted chickpeas.',
            'foods_to_avoid': 'White bread, white rice, sugary cereals, fruit juices, deep-fried snacks (pakora, kachori).',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Annual eye exam. Control blood sugar and blood pressure strictly.'
        },
        'moderate': {
            'general_advice': 'Maintain balanced meals with controlled carbohydrates. Strict blood sugar control is essential.',
            'morning_foods': 'Oats with chia seeds, ragi porridge, Greek yogurt, boiled eggs, apple, berries, whole grain toast.',
            'midday_foods': 'Baked fish, grilled tofu, millet roti, steamed broccoli, masoor dal, cabbage stir fry, leafy greens (saag).',
            'evening_foods': 'Baked fish, grilled tofu, millet roti, steamed broccoli, masoor dal, cabbage stir fry, leafy greens (saag).',
            'snack_foods': 'Almonds, walnuts, roasted chickpeas, carrot sticks, low fat yogurt, dark chocolate (70%+).',
            'foods_to_avoid': 'Sugary foods (mithai), fried snacks, high-sodium pickles, processed foods, excessive red meat.',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Eye exams every six months, control blood sugar, exercise, avoid smoking.'
        },
        'severe': {
            'general_advice': 'Strict dietary control is critical. Consult a nutritionist. Focus on antioxidant-rich foods.',
            'morning_foods': 'Steel-cut oats with flaxseeds, egg whites, berries, unsweetened almond milk.',
            'midday_foods': 'Large green salad with grilled chicken/paneer, quinoa, lentil soup (dal), steamed spinach (palak).',
            'evening_foods': 'Baked fish, steamed asparagus, small portion of millets or dalia.',
            'snack_foods': 'Walnuts, almonds, handful of berries, cucumber slices.',
            'foods_to_avoid': 'All processed foods, all sugary drinks, white rice, naan, roti, red meat, high-fat dairy (malai).',
            'eye_exercises': 'Gentle eye rolling and palming. Avoid straining.',
            'eye_care_recommendations': 'Immediate consultation with a retina specialist. Frequent checkups (every 3-4 months).'
        },
        'proliferative': {
            'general_advice': 'This is a critical stage. Medical treatment is primary. Diet must be extremely strict to support treatment.',
            'morning_foods': 'Vegetable smoothie, scrambled egg whites, small bowl of ragi porridge.',
            'midday_foods': 'Clear vegetable soup, large portion of steamed greens (palak, methi), grilled fish.',
            'evening_foods': 'Lentil soup (moong dal), tofu with vegetables, avoid heavy carbs.',
            'snack_foods': 'Small handful of walnuts, avocado slices.',
            'foods_to_avoid': 'All sugars, all fried food, all processed foods, high-sodium foods, alcohol, red meat.',
            'eye_exercises': 'Rest your eyes. Palming. Avoid any exercises that strain the eye.',
            'eye_care_recommendations': 'Under active treatment from a specialist. Diet is supportive, not curative.'
        }
    },
    
    # --- India (South) ('IN-SO') PLANS ---
    'IN-SO': {
        'no_dr': {
            'general_advice': 'Maintain a healthy lifestyle and balanced diet. Monitor blood sugar regularly.',
            'morning_foods': 'Idli (2-3), plain dosa (1), sambar, coconut chutney (small qty), egg whites.',
            'midday_foods': 'Small portion of brown rice, sambar, vegetable poriyal (stir-fry), salad, curd.',
            'evening_foods': 'Ragi dosa, millet idli, or grilled fish with vegetables. Avoid rice at night.',
            'snack_foods': 'Fruits (guava, papaya), nuts, roasted chana, buttermilk (unsalted).',
            'foods_to_avoid': 'Sweet Pongal, sugary coffee/tea, processed snacks, fried vada, bonda.',
            'eye_exercises': 'Standard eye exercises: 20-20-20 rule.',
            'eye_care_recommendations': 'Annual eye checkup. Wear sunglasses outdoors.'
        },
        'mild': {
            'general_advice': 'Focus on high-fiber, low-glycemic foods. Control rice portions strictly. Increase vegetable intake.',
            'morning_foods': 'Ragi or millet idli/dosa, oats, sambar, egg whites.',
            'midday_foods': 'Brown rice (small cup), more sambar/rasam, leafy green stir-fry (keerai), fish curry (non-coconut base).',
            'evening_foods': 'Vegetable soup, grilled fish/paneer, quinoa, or millet-based dishes.',
            'snack_foods': 'Apple, guava, almonds, walnuts, roasted chickpeas, buttermilk.',
            'foods_to_avoid': 'White rice, rava idli/dosa, fruit juices, deep-fried snacks, coconut-heavy curries.',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Annual eye exam. Control blood sugar and blood pressure strictly.'
        },
        'moderate': {
            'general_advice': 'Maintain balanced meals with controlled carbohydrates. Strict blood sugar control is essential.',
            'morning_foods': 'Oats with chia seeds, ragi porridge, Greek yogurt, boiled eggs, apple, berries.',
            'midday_foods': 'Baked fish, grilled tofu, millet rice, steamed broccoli, masoor dal, cabbage poriyal.',
            'evening_foods': 'Baked fish, grilled tofu, millet dosa, steamed broccoli, masoor dal, cabbage poriyal.',
            'snack_foods': 'Almonds, walnuts, roasted chickpeas, carrot sticks, low fat yogurt, dark chocolate (70%+).',
            'foods_to_avoid': 'Sugary foods (payasam), fried snacks, high-sodium pickles, processed foods, excessive red meat.',
            'eye_exercises': 'Eye rolling, Palming, Focus shifting exercises.',
            'eye_care_recommendations': 'Eye exams every six months, control blood sugar, exercise, avoid smoking.'
        },
        'severe': {
            'general_advice': 'Strict dietary control is critical. Consult a nutritionist. Focus on antioxidant-rich foods.',
            'morning_foods': 'Steel-cut oats with flaxseeds, egg whites, berries, unsweetened almond milk.',
            'midday_foods': 'Large green salad with grilled chicken/tofu, quinoa, lentil soup (rasam), steamed spinach.',
            'evening_foods': 'Baked fish (salmon, mackerel), steamed asparagus, small portion of millets.',
            'snack_foods': 'Walnuts, almonds, handful of berries, cucumber slices.',
            'foods_to_avoid': 'All processed foods, all sugary drinks, white rice, idli/dosa, red meat, high-fat dairy.',
            'eye_exercises': 'Gentle eye rolling and palming. Avoid straining.',
            'eye_care_recommendations': 'Immediate consultation with a retina specialist. Frequent checkups (every 3-4 months).'
        },
        'proliferative': {
            'general_advice': 'This is a critical stage. Medical treatment is primary. Diet must be extremely strict to support treatment.',
            'morning_foods': 'Vegetable smoothie, scrambled egg whites, small bowl of ragi porridge.',
            'midday_foods': 'Clear vegetable soup (rasam), large portion of steamed greens, grilled fish.',
            'evening_foods': 'Lentil soup (moong dal), tofu with vegetables, avoid heavy carbs.',
            'snack_foods': 'Small handful of walnuts, avocado slices.',
            'foods_to_avoid': 'All sugars, all fried food, all processed foods, high-sodium foods, alcohol, red meat.',
            'eye_exercises': 'Rest your eyes. Palming. Avoid any exercises that strain the eye.',
            'eye_care_recommendations': 'Under active treatment from a specialist. Diet is supportive, not curative.'
        }
    },
}


# ==============================================================================
# --- 3. DATABASE POPULATION SCRIPT (No need to edit below) ---
# ==============================================================================

def populate_database():
    print("--- Starting to populate database ---")

    # --- 1. Create Countries ---
    print("\nProcessing Countries...")
    for country_data in COUNTRY_LIST:
        country, created = Country.objects.get_or_create(
            code=country_data['code'],
            defaults={
                'name': country_data['name'],
                'common_foods': country_data['common_foods']
            }
        )
        if created:
            print(f"  > CREATED country: {country.name}")
        else:
            print(f"  > Country '{country.name}' already exists. Skipping.")

    # --- 2. Create Default Diet Plans ---
    print("\nProcessing DEFAULT Diet Plans...")
    default_plans = DIET_DATA.get('DEFAULT')
    if not default_plans:
        print("ERROR: 'DEFAULT' key missing from DIET_DATA. Cannot create default plans.")
        sys.exit()
        
    for stage_key, plan_details in default_plans.items():
        rec, created = DietaryRecommendation.objects.get_or_create(
            condition=stage_key,
            is_default=True,
            country=None,
            defaults=plan_details
        )
        if created:
            print(f"  > CREATED DEFAULT diet for: {stage_key}")
        else:
            print(f"  > DEFAULT diet for {stage_key} already exists. Skipping.")

    # --- 3. Create Country-Specific Diet Plans ---
    print("\nProcessing Country-Specific Diet Plans...")
    for country_code, plans in DIET_DATA.items():
        if country_code == 'DEFAULT':
            continue
        
        try:
            country_obj = Country.objects.get(code=country_code)
        except Country.DoesNotExist:
            print(f"  ! WARNING: Country with code '{country_code}' not found in DB. Skipping its diets.")
            continue
            
        print(f"\n  Processing plans for: {country_obj.name}")
        for stage_key, plan_details in plans.items():
            if stage_key not in ['no_dr', 'mild', 'moderate', 'severe', 'proliferative']:
                print(f"    ! WARNING: Unknown stage key '{stage_key}' for '{country_code}'. Skipping.")
                continue

            rec, created = DietaryRecommendation.objects.get_or_create(
                condition=stage_key,
                country=country_obj,
                is_default=False,
                defaults=plan_details
            )
            if created:
                print(f"    > CREATED '{country_obj.name}' diet for: {stage_key}")
            else:
                print(f"    > '{country_obj.name}' diet for {stage_key} already exists. Skipping.")

    print("\n--- Database population complete! ---")

# --- Run the function ---
if __name__ == "__main__":
    
    # Safety check
    if input("This will clear and reload ALL countries and diets. Are you sure? (yes/no): ").lower() != 'yes':
        print("Operation cancelled.")
        sys.exit()

    # Clear old data
    print("Clearing old data...")
    DietaryRecommendation.objects.all().delete()
    Country.objects.all().delete()
    print("Old data cleared.")

    # Populate new data
    populate_database()