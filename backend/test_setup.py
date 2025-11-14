"""
Test script to verify backend setup and dependencies
"""
import sys

def test_imports():
    """Test all required imports"""
    print("Testing imports...")
    try:
        import flask
        print("✓ Flask")
        import flask_cors
        print("✓ Flask-CORS")
        import sklearn
        print("✓ scikit-learn")
        import pandas
        print("✓ pandas")
        import numpy
        print("✓ numpy")
        import nltk
        print("✓ NLTK")
        import matplotlib
        print("✓ matplotlib")
        import seaborn
        print("✓ seaborn")
        import joblib
        print("✓ joblib")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_modules():
    """Test custom modules can be loaded"""
    print("\nTesting custom modules...")
    try:
        from data_loader import DataLoader
        print("✓ data_loader.DataLoader")
        
        from ml_pipeline import MLPipeline
        print("✓ ml_pipeline.MLPipeline")
        
        from logger import global_logger
        print("✓ logger.global_logger")
        
        return True
    except ImportError as e:
        print(f"✗ Module import error: {e}")
        return False

def test_data_generation():
    """Test data generation"""
    print("\nTesting data generation...")
    try:
        from data_loader import DataLoader
        loader = DataLoader()
        
        # Test IMDB data
        texts, labels, label_names = loader.load_dataset('imdb')
        print(f"✓ IMDb dataset: {len(texts)} samples, {len(set(labels))} classes")
        
        # Test news data
        texts, labels, label_names = loader.load_dataset('news')
        print(f"✓ News dataset: {len(texts)} samples, {len(set(labels))} classes")
        
        return True
    except Exception as e:
        print(f"✗ Data generation error: {e}")
        return False

def test_ml_models():
    """Test ML model instantiation"""
    print("\nTesting ML models...")
    try:
        from ml_pipeline import MLPipeline
        pipeline = MLPipeline()
        
        model_ids = ['logistic', 'naive_bayes', 'svm']
        for model_id in model_ids:
            model = pipeline.get_model(model_id)
            print(f"✓ {model_id}: {type(model).__name__}")
        
        return True
    except Exception as e:
        print(f"✗ ML model error: {e}")
        return False

def main():
    """Run all tests"""
    print("="*50)
    print("Backend Setup Validation")
    print("="*50)
    
    tests = [
        ("Import dependencies", test_imports),
        ("Custom modules", test_modules),
        ("Data generation", test_data_generation),
        ("ML models", test_ml_models),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Test '{name}' failed with exception: {e}")
            results.append((name, False))
    
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    
    all_passed = True
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {name}")
        if not passed:
            all_passed = False
    
    print("="*50)
    
    if all_passed:
        print("\n✓ All tests passed! Backend is ready to run.")
        print("\nYou can now start the backend with:")
        print("  python app.py")
        return 0
    else:
        print("\n✗ Some tests failed. Please install missing dependencies:")
        print("  pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())
