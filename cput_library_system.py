"""
ICE262 - Python OOP Assignment
CPUT Library Management System
Group Assignment - September 2025

This system manages library resources and users for Cape Peninsula University of Technology
using Object-Oriented Programming principles.
"""

from datetime import datetime
from typing import List, Optional

# ========================================
# BASE CLASSES
# ========================================

class Resource:
    """
    Base class representing a general library resource.
    """
    def __init__(self, resource_id, title, availability = True):
        self.resource_id = resource_id
        self.title = title
        self.availability = availability
        self.date_added = datetime.now()
    
    def get_details(self):
        """
        Get basic details of the resource.
        """
        status = "Available" if self.availability else "Checked Out"
        return f"Resource ID: {self.resource_id}\nTitle: {self.title}\nStatus: {status}\nDate Added: {self.date_added.strftime('%Y-%m-%d')}"
    
    def check_out(self):
        """Mark resource as checked out."""
        if self.availability:
            self.availability = False
            return True
        return False
    
    def return_resource(self):
        """Mark resource as returned and available."""
        self.availability = True


class User:
    """
    Base class representing a general library user.
    """
    def __init__(self, user_id, name, email, phone):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.registration_date = datetime.now()
        self.borrowed_items = []
    
    def get_details(self):
        """
        Get basic details of the user.
        """
        return f"User ID: {self.user_id}\nName: {self.name}\nEmail: {self.email}\nPhone: {self.phone}\nRegistered: {self.registration_date.strftime('%Y-%m-%d')}\nItems Borrowed: {len(self.borrowed_items)}"


# ========================================
# RESOURCE SUBCLASSES
# ========================================

class Book(Resource):
    """
    Subclass of Resource representing a book.
    """
    
    def __init__(self, resource_id, title, author, genre, isbn, pages, availability = True):
        super().__init__(resource_id, title, availability)
        self.author = author
        self.genre = genre
        self.isbn = isbn
        self.pages = pages
    
    def get_details(self):
        """
        Get detailed information about the book.
        """
        base_details = super().get_details()
        book_details = f"\nAuthor: {self.author}\nGenre: {self.genre}\nISBN: {self.isbn}\nPages: {self.pages}"
        return f"=== BOOK DETAILS ===\n{base_details}{book_details}"


class Magazine(Resource):
    """
    Subclass of Resource representing a magazine.
    """
    def __init__(self, resource_id, title, issue_number, publication_date, publisher, frequency, availability = True):
        super().__init__(resource_id, title, availability)
        self.issue_number = issue_number
        self.publication_date = publication_date
        self.publisher = publisher
        self.frequency = frequency
    
    def get_details(self):
        """
        Get detailed information about the magazine.
        """
        base_details = super().get_details()
        magazine_details = f"\nIssue Number: {self.issue_number}\nPublication Date: {self.publication_date}\nPublisher: {self.publisher}\nFrequency: {self.frequency}"
        return f"=== MAGAZINE DETAILS ===\n{base_details}{magazine_details}"


class DVD(Resource):
    """
    Subclass of Resource representing a DVD.
    """
    
    def __init__(self, resource_id, title, director, duration, genre, rating, release_year, availability = True):
        """
        Initialize a DVD object.
        """
        super().__init__(resource_id, title, availability)
        self.director = director
        self.duration = duration
        self.genre = genre
        self.rating = rating
        self.release_year = release_year
    
    def get_details(self):
        """
        Get detailed information about the DVD.
        """
        base_details = super().get_details()
        dvd_details = f"\nDirector: {self.director}\nDuration: {self.duration} minutes\nGenre: {self.genre}\nRating: {self.rating}\nRelease Year: {self.release_year}"
        return f"=== DVD DETAILS ===\n{base_details}{dvd_details}"


class DigitalMedia(Resource):
    """
    Subclass of Resource representing digital media.
    """
    def __init__(self, resource_id, title, file_format, access_link, file_size, availability: bool = True):
        super().__init__(resource_id, title, availability)
        self.file_format = file_format
        self.access_link = access_link
        self.file_size = file_size
        self.download_count = 0
    
    def download(self):
        """Increment download count when media is accessed."""
        self.download_count += 1
    
    def get_details(self):
        """
        Get detailed information about the digital media.
        """
        base_details = super().get_details()
        digital_details = f"\nFile Format: {self.file_format}\nAccess Link: {self.access_link}\nFile Size: {self.file_size}\nDownload Count: {self.download_count}"
        return f"=== DIGITAL MEDIA DETAILS ===\n{base_details}{digital_details}"


# ========================================
# USER SUBCLASSES
# ========================================

class Student(User):
    """
    Subclass of User representing a student user.
    """
    
    def __init__(self, user_id, name, email, phone, student_id, course, year_of_study, faculty):
        super().__init__(user_id, name, email, phone)
        self.student_id = student_id
        self.course = course
        self.year_of_study = year_of_study
        self.faculty = faculty
        self.max_borrow_limit = 5  # Students can borrow up to 5 items    
    
    def get_details(self):
        """
        Get detailed information about the student.
        """
        base_details = super().get_details()
        student_details = f"\nStudent ID: {self.student_id}\nCourse: {self.course}\nYear of Study: {self.year_of_study}\nFaculty: {self.faculty}\nBorrow Limit: {self.max_borrow_limit}"
        return f"=== STUDENT DETAILS ===\n{base_details}{student_details}"


class Staff(User):
    """
    Subclass of User representing a staff member.
    """
    def __init__(self, user_id, name, email, phone, staff_id, department, position, access_level="standard"):
        super().__init__(user_id, name, email, phone)
        self.staff_id = staff_id
        self.department = department
        self.position = position
        self.access_level = access_level
        self.max_borrow_limit = 10  # Staff can borrow up to 10 items
        
    def get_details(self):
        """
        Get detailed information about the staff.
        """
        base_details = super().get_details()
        staff_details = f"\nStaff ID: {self.staff_id}\nDepartment: {self.department}\nPosition: {self.position}\nAccess Level: {self.access_level}\nBorrow Limit: {self.max_borrow_limit}"
        return f"=== STAFF DETAILS ===\n{base_details}{staff_details}"


# ========================================
# LIBRARY MANAGEMENT SYSTEM
# ========================================

class LibrarySystem:
    """
    Main library management system that coordinates all resources and users.
    """
    
    def __init__(self):
        """Initialize the library system with empty collections."""
        self.resources = []
        self.users = []
    
    def add_resource(self, resource: Resource):
        """Add a resource to the library system."""
        self.resources.append(resource)
        print(f"Added resource: {resource.title}")
    
    def add_user(self, user: User):
        """Add a user to the library system."""
        self.users.append(user)
        print(f"Registered user: {user.name}")
    
    def find_resource_by_id(self, resource_id: str) -> Optional[Resource]:
        """Find a resource by its ID."""
        for resource in self.resources:
            if resource.resource_id == resource_id:
                return resource
        return None
    
    def find_user_by_id(self, user_id: str) -> Optional[User]:
        """Find a user by their ID."""
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None
    
    def search_resources_by_title(self, title: str) -> List[Resource]:
        """Search for resources by title (case-insensitive)."""
        return [resource for resource in self.resources if title.lower() in resource.title.lower()]
    
    def search_resources_by_author(self, author: str) -> List[Book]:
        """Search for books by author."""
        return [resource for resource in self.resources if isinstance(resource, Book) and author.lower() in resource.author.lower()]
    
    def list_all_resources(self):
        """Display all resources in the system."""
        if not self.resources:
            print("No resources in the system.")
            return
        
        print("\n" + "="*50)
        print("ALL LIBRARY RESOURCES")
        print("="*50)
        for i, resource in enumerate(self.resources, 1):
            print(f"\n{i}. {resource.get_details()}")
            print("-" * 30)
    
    def list_all_users(self):
        """Display all users in the system."""
        if not self.users:
            print("No users in the system.")
            return
        
        print("\n" + "="*50)
        print("ALL LIBRARY USERS")
        print("="*50)
        for i, user in enumerate(self.users, 1):
            print(f"\n{i}. {user.get_details()}")
            print("-" * 30)
    
    def list_available_resources(self):
        """Display all available resources."""
        available = [resource for resource in self.resources if resource.availability]
        if not available:
            print("No resources are currently available.")
            return
        
        print("\n" + "="*50)
        print("AVAILABLE RESOURCES")
        print("="*50)
        for i, resource in enumerate(available, 1):
            print(f"\n{i}. {resource.get_details()}")
            print("-" * 30)


# ========================================
# DEMONSTRATION AND TESTING
# ========================================

def create_sample_data():
    """
    Sample data with CPUT-specific information for testing.
    """
    library = LibrarySystem()
    
    # Sample Books with South African authors and relevant content
    book1 = Book("B001", "The Whale Caller", "Zakes Mda", "Fiction", "978-0-14-302757-6", 320)
    book2 = Book("B002", "Born a Crime", "Trevor Noah", "Biography", "978-0-385-68156-8", 304)
    book3 = Book("B003", "Ways of Dying", "Zakes Mda", "Fiction", "978-0-19-570757-2", 208)
    book4 = Book("B004", "Engineering Mathematics", "K.A. Stroud", "Textbook", "978-1-137-03119-1", 1216, False)
    
    # Sample Magazines
    mag1 = Magazine("M001", "Engineering News", 45, "2025-08-15", "Creamer Media", "Weekly")
    mag2 = Magazine("M002", "Cape Business News", 23, "2025-09-01", "Cape Media Corp", "Monthly")
    
    # Sample DVDs
    dvd1 = DVD("D001", "District 9", "Neill Blomkamp", 112, "Sci-Fi", "16V", 2009)
    dvd2 = DVD("D002", "Invictus", "Clint Eastwood", 134, "Drama", "PG13", 2009, False)
    
    # Sample Digital Media
    digital1 = DigitalMedia("DM001", "Python Programming Guide", "PDF", "https://library.cput.ac.za/resources/python-guide.pdf", "15.2 MB")
    digital2 = DigitalMedia("DM002", "Introduction to AI Lecture Series", "MP4", "https://library.cput.ac.za/videos/ai-intro.mp4", "2.1 GB")
    
    # Add resources to library
    for resource in [book1, book2, book3, book4, mag1, mag2, dvd1, dvd2, digital1, digital2]:
        library.add_resource(resource)
    
    # Sample Students with CPUT student numbers and email format
    student1 = Student("U001", "Sipho Mbeki", "220123456@mycput.ac.za", "021-555-0101", "220123456", "Electrical Engineering", 3, "Engineering")
    student2 = Student("U002", "Thandiwe Nkomo", "220234567@mycput.ac.za", "021-555-0102", "220234567", "Information Technology", 2, "Informatics & Design")
    student3 = Student("U003", "Kyle Anderson", "220345678@mycput.ac.za", "021-555-0103", "220345678", "Business Management", 1, "Business & Management Sciences")
    
    # Sample Staff with CPUT email format
    staff1 = Staff("S001", "Dr. Fatima Hassan", "hassanf@cput.ac.za", "021-460-3456", "EMP001", "Computer Science", "Senior Lecturer", "elevated")
    staff2 = Staff("S002", "Prof. Johan Van Der Merwe", "vandermerwe@cput.ac.za", "021-460-3789", "EMP002", "Electrical Engineering", "Professor", "admin")
    staff3 = Staff("S003", "Ms. Nokuthula Dlamini", "dlaminin@cput.ac.za", "021-460-3234", "EMP003", "Library Services", "Librarian", "admin")
    
    # Add users to library
    for user in [student1, student2, student3, staff1, staff2, staff3]:
        library.add_user(user)
    
    return library


def main():
    """
    Main function demonstrating the library management system functionality.
    """
    print("="*60)
    print("CAPE PENINSULA UNIVERSITY OF TECHNOLOGY")
    print("LIBRARY MANAGEMENT SYSTEM")
    print("ICE262 - Python OOP Assignment")
    print("="*60)
    
    # Create and populate the library system
    library = create_sample_data()
    
    # Demonstrate functionality
    print("\n1. LISTING ALL RESOURCES:")
    library.list_all_resources()
    
    print("\n\n2. LISTING ALL USERS:")
    library.list_all_users()
    
    print("\n\n3. SEARCHING FOR BOOKS BY AUTHOR 'Zakes Mda':")
    zakes_books = library.search_resources_by_author("Zakes Mda")
    for book in zakes_books:
        print(f"\nFound: {book.get_details()}")
    
    print("\n\n4. SEARCHING RESOURCES BY TITLE 'Engineering':")
    engineering_resources = library.search_resources_by_title("Engineering")
    for resource in engineering_resources:
        print(f"\nFound: {resource.get_details()}")
    
    print("\n\n5. FINDING SPECIFIC USER:")
    student = library.find_user_by_id("U001")
    if student:
        print(f"\nUser Found:\n{student.get_details()}")
    
    print("\n\n6. LISTING AVAILABLE RESOURCES:")
    library.list_available_resources()
    
    print("\n\n7. DEMONSTRATING RESOURCE CHECK-OUT:")
    book_to_checkout = library.find_resource_by_id("B001")
    if book_to_checkout:
        print(f"\nBefore checkout: {book_to_checkout.title} - Available: {book_to_checkout.availability}")
        book_to_checkout.check_out()
        print(f"After checkout: {book_to_checkout.title} - Available: {book_to_checkout.availability}")
    
    print("\n\n8. DEMONSTRATING DIGITAL MEDIA DOWNLOAD:")
    digital_resource = library.find_resource_by_id("DM001")
    if digital_resource and isinstance(digital_resource, DigitalMedia):
        print(f"\nBefore download: Downloads = {digital_resource.download_count}")
        digital_resource.download()
        digital_resource.download()
        print(f"After downloads: Downloads = {digital_resource.download_count}")
    
    print("\n" + "="*60)
    print("DEMONSTRATION COMPLETE")
    print("="*60)


# ========================================
# PROGRAM ENTRY POINT
# ========================================

if __name__ == "__main__":
    main()