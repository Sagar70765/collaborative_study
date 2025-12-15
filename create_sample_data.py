#!/usr/bin/env python
import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth.models import User
from api.models import StudyNote, Tag

def create_sample_data():
    print("📝 Creating sample data...")
    
    # Create sample users
    user1, created = User.objects.get_or_create(
        username='alice',
        defaults={'email': 'alice@example.com', 'first_name': 'Alice', 'last_name': 'Smith'}
    )
    if created:
        user1.set_password('password123')
        user1.save()
        print(f"✅ Created user: {user1.username}")
    
    user2, created = User.objects.get_or_create(
        username='bob',
        defaults={'email': 'bob@example.com', 'first_name': 'Bob', 'last_name': 'Johnson'}
    )
    if created:
        user2.set_password('password123')
        user2.save()
        print(f"✅ Created user: {user2.username}")
    
    # Create sample tags
    tags_data = [
        {'name': 'Mathematics', 'color': '#3B82F6'},
        {'name': 'Science', 'color': '#10B981'},
        {'name': 'History', 'color': '#F59E0B'},
        {'name': 'Programming', 'color': '#EF4444'},
        {'name': 'Literature', 'color': '#8B5CF6'},
        {'name': 'Physics', 'color': '#06B6D4'},
        {'name': 'Chemistry', 'color': '#84CC16'},
    ]
    
    tags = []
    for tag_data in tags_data:
        tag, created = Tag.objects.get_or_create(**tag_data)
        tags.append(tag)
        if created:
            print(f"✅ Created tag: {tag.name}")
    
    # Create sample study notes for Alice
    alice_notes = [
        {
            'title': 'Introduction to Calculus',
            'content': 'Calculus is the mathematical study of continuous change. It has two major branches: differential calculus and integral calculus. Differential calculus concerns instantaneous rates of change and slopes of curves, while integral calculus concerns accumulation of quantities and areas under or between curves.',
            'category': 'Mathematics',
            'owner': user1,
            'is_public': True,
            'tags': [tags[0], tags[5]]  # Mathematics, Physics
        },
        {
            'title': 'Python Programming Basics',
            'content': 'Python is a high-level, interpreted programming language known for its simplicity and readability. Key concepts include variables, data types, control structures, functions, and object-oriented programming. Python uses indentation to define code blocks instead of curly braces.',
            'category': 'Programming',
            'owner': user1,
            'is_public': True,
            'tags': [tags[3]]  # Programming
        },
        {
            'title': 'World War II Summary',
            'content': 'World War II was a global war that lasted from 1939 to 1945. It involved the vast majority of the world\'s countries forming two opposing military alliances: the Allies and the Axis powers. The war resulted in 70 to 85 million fatalities, making it the deadliest conflict in human history.',
            'category': 'History',
            'owner': user1,
            'is_public': False,
            'tags': [tags[2]]  # History
        },
    ]
    
    # Create sample study notes for Bob
    bob_notes = [
        {
            'title': 'Organic Chemistry Fundamentals',
            'content': 'Organic chemistry is the study of the structure, properties, composition, reactions, and preparation of carbon-containing compounds. Most organic compounds contain carbon and hydrogen, and many also include oxygen, nitrogen, and other elements.',
            'category': 'Chemistry',
            'owner': user2,
            'is_public': True,
            'tags': [tags[1], tags[6]]  # Science, Chemistry
        },
        {
            'title': 'Shakespeare\'s Hamlet Analysis',
            'content': 'Hamlet is a tragedy written by William Shakespeare. The play tells the story of Prince Hamlet seeking revenge on his uncle Claudius for murdering his father. Key themes include revenge, madness, mortality, and the nature of truth.',
            'category': 'Literature',
            'owner': user2,
            'is_public': True,
            'tags': [tags[4]]  # Literature
        },
        {
            'title': 'Quantum Mechanics Overview',
            'content': 'Quantum mechanics is a fundamental theory in physics that describes the physical properties of nature at the scale of atoms and subatomic particles. Key principles include wave-particle duality, uncertainty principle, and quantum entanglement.',
            'category': 'Physics',
            'owner': user2,
            'is_public': True,
            'tags': [tags[5], tags[0]]  # Physics, Mathematics
        },
    ]
    
    # Create all notes
    all_notes_data = alice_notes + bob_notes
    
    for note_data in all_notes_data:
        note = StudyNote.objects.create(
            title=note_data['title'],
            content=note_data['content'],
            category=note_data['category'],
            owner=note_data['owner'],
            is_public=note_data['is_public']
        )
        note.tags.set(note_data['tags'])
        print(f"✅ Created note: {note.title} by {note.owner.username}")
    
    print("\n🎉 Sample data created successfully!")
    print("\n📋 Test Accounts:")
    print(f"   Alice: alice / password123")
    print(f"   Bob: bob / password123")
    print("\n🌐 Access the application at: http://localhost:3000")

if __name__ == '__main__':
    create_sample_data()