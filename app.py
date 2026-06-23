import argparse

from src.predict import predict_one
from src.train import train_model


def build_parser():
    parser = argparse.ArgumentParser(
        description="Demo reproducible: del notebook al contenedor"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("train", help="Entrena el modelo y guarda artefactos")

    predict_parser = subparsers.add_parser("predict", help="Predice churn para un cliente")
    predict_parser.add_argument("--age", type=float, required=True)
    predict_parser.add_argument("--monthly-charges", type=float, required=True)
    predict_parser.add_argument("--support-tickets", type=float, required=True)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "train":
        metrics = train_model()
        print("Modelo entrenado")
        print(f"accuracy={metrics['accuracy']:.3f}")
        print("Artefacto guardado en artifacts/model.joblib")
        return

    prediction = predict_one(
        age=args.age,
        monthly_charges=args.monthly_charges,
        support_tickets=args.support_tickets,
    )
    print(f"prediccion_churn={prediction}")


if __name__ == "__main__":
    main()
