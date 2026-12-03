from playwright.sync_api import sync_playwright

URL_FORM = "https://nbra-pr-safetyquality-app.azurewebsites.net/Survey/Nestle/AAA/34"
DEPARTAMENTO = "Administrativo-Engenharia"

# Perfil exclusivo da automação (independente do seu Edge normal)
EDGE_AUTOMATION_PROFILE = r"C:\Temp\edge-playwright-work"

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=EDGE_AUTOMATION_PROFILE,
        channel="msedge",
        headless=False,
    )

    page = context.new_page()
    page.goto(URL_FORM, wait_until="domcontentloaded")

    # Só na PRIMEIRA vez você faz login
    input("👉 Faça login na conta Trabalho UMA VEZ e pressione ENTER...")

    page.get_by_text(
        "Selecione o departamento que você pertence",
        exact=False
    ).wait_for(timeout=30000)

    page.get_by_text("Selecione um departamento", exact=False).click()
    page.get_by_text(DEPARTAMENTO, exact=True).click()

    print("✅ Departamento selecionado")

    input("ENTER para finalizar...")
    context.close()
