import os
from werkzeug.utils import secure_filename
from datetime import datetime
import uuid

class FileHandler:
    """Utility class for handling file operations"""
    
    def __init__(self, upload_folder='uploads', allowed_extensions={'pdf', 'docx'}):
        self.upload_folder = upload_folder
        self.allowed_extensions = allowed_extensions
        
        # Create upload folder if it doesn't exist
        os.makedirs(upload_folder, exist_ok=True)
    
    def allowed_file(self, filename: str) -> bool:
        """Check if file extension is allowed"""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in self.allowed_extensions
    
    def save_file(self, file, user_id: int) -> dict:
        """
        Save uploaded file with secure filename
        
        Args:
            file: FileStorage object from request
            user_id: ID of user uploading the file
            
        Returns:
            Dictionary with file information
        """
        # Get secure filename
        original_filename = secure_filename(file.filename)
        file_extension = original_filename.rsplit('.', 1)[1].lower()
        
        # Generate unique filename
        unique_filename = f"{user_id}_{uuid.uuid4().hex[:10]}_{datetime.now().strftime('%Y%m%d%H%M%S')}.{file_extension}"
        
        # Create user-specific subfolder
        user_folder = os.path.join(self.upload_folder, str(user_id))
        os.makedirs(user_folder, exist_ok=True)
        
        # Full file path
        file_path = os.path.join(user_folder, unique_filename)
        
        # Save file
        file.save(file_path)
        
        # Get file size
        file_size = os.path.getsize(file_path)
        
        return {
            'filename': unique_filename,
            'original_filename': original_filename,
            'file_path': file_path,
            'file_type': file_extension,
            'file_size': file_size
        }
    
    def delete_file(self, file_path: str) -> bool:
        """
        Delete file from filesystem
        
        Args:
            file_path: Path to file to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception as e:
            print(f"Error deleting file: {e}")
            return False
    
    def get_file_path(self, filename: str, user_id: int) -> str:
        """Get full path for a file"""
        return os.path.join(self.upload_folder, str(user_id), filename)
    
    def file_exists(self, filename: str, user_id: int) -> bool:
        """Check if file exists"""
        file_path = self.get_file_path(filename, user_id)
        return os.path.exists(file_path)
