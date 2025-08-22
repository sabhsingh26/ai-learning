import numpy as np

class VectorOperations:
    @staticmethod
    def vector_addition(v1, v2):
        """Add two vectors"""
        return np.array(v1) + np.array(v2)
    
    @staticmethod
    def dot_product(v1, v2):
        """Calculate dot product"""
        return np.dot(v1, v2)
    
    @staticmethod
    def vector_magnitude(v):
        """Calculate vector magnitude"""
        return np.linalg.norm(v)

if __name__ == "__main__":
    # Example usage
    vec1 = np.array([1, 2, 3])
    vec2 = np.array([4, 5, 6])
    ops = VectorOperations()
    # Test vector operations
