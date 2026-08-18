"""Prediction service interface. Concrete ML calls will be implemented outside Django."""

class PredictionService:
    @staticmethod
    def predict(election, constituency, model_name='placeholder'):
        # For now, return a placeholder response.
        return {
            'election': election.id,
            'constituency': constituency.id,
            'model_name': model_name,
            'predicted_party': None,
            'probability': None,
        }
