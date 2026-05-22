from .audio import list_audio_assets, validate_audio_environment


def main() -> None:
    print("Buscaminas - demo base para Jira + GitHub")
    print("El juego se implementara en tareas futuras del sprint.")
    print(f"Entorno musical preparado con {len(list_audio_assets())} recursos declarados.")

    problems = validate_audio_environment()
    if problems:
        print("Advertencias de audio:")
        for problem in problems:
            print(f"- {problem}")


if __name__ == "__main__":
    main()
