"""
Simple Giskard Demo Runner
This script demonstrates Giskard's capabilities using the Titanic classification example.
"""
import sys
import pandas as pd

# Add the giskard directory to the path
sys.path.insert(0, r'c:\Users\bolle\Giskard\giskard-oss-main')

try:
    import giskard
    from giskard.demo.titanic_classification import get_model_and_df, get_test_df
    
    print("=" * 60)
    print("Giskard Demo - Titanic Survival Prediction")
    print("=" * 60)
    
    # Load the model and test data
    print("\n1. Loading Titanic classification model and test data...")
    model, test_df = get_model_and_df()
    print(f"   ✓ Model loaded successfully")
    print(f"   ✓ Test dataset shape: {test_df.shape}")
    
    # Show sample predictions
    print("\n2. Running sample predictions...")
    sample_data = test_df.head(5).drop('Survived', axis=1)
    predictions = model.predict(sample_data)
    
    print("\n   Sample predictions:")
    for idx, (_, row) in enumerate(sample_data.iterrows()):
        print(f"   - Passenger {idx+1}: {row['Name'][:30]}... -> Predicted: {predictions[idx]}")
    
    # Wrap model and dataset for Giskard
    print("\n3. Wrapping model and dataset for Giskard...")
    
    feature_names = [col for col in test_df.columns if col != 'Survived']
    wrapped_model = giskard.Model(
        model=model,
        model_type="classification",
        name="Titanic Survival Classifier",
        feature_names=feature_names,
        classification_labels=["no", "yes"]
    )
    
    wrapped_dataset = giskard.Dataset(
        df=test_df,
        target="Survived",
        name="Titanic Test Dataset"
    )
    
    print(f"   ✓ Model wrapped successfully")
    print(f"   ✓ Dataset wrapped successfully")
    
    print("\n" + "=" * 60)
    print("Demo completed successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("- Use wrapped_model.predict(wrapped_dataset) to test predictions")
    print("- Run giskard.scan(wrapped_model, wrapped_dataset) to detect issues")
    print("- Create custom test suites for your model")
    print("\nFor more examples, check the docs/getting_started/quickstart/ folder")
    
except ImportError as e:
    print(f"Error: Failed to import required modules.")
    print(f"Details: {e}")
    print("\nPlease install Giskard first:")
    print("  pip install giskard")
except Exception as e:
    print(f"Error running demo: {e}")
    import traceback
    traceback.print_exc()
