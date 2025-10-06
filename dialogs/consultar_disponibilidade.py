from botbuilder.dialogs import ComponentDialog
from botbuilder.core import UserState, MessageFactory
from botbuilder.dialogs.prompts import ChoicePrompt, TextPrompt, DateTimePrompt, PromptOptions
from botbuilder.dialogs import WaterfallDialog, WaterfallStepContext
from botbuilder.dialogs.choices import Choice

class ConsultarDisponibilidadeDialog(ComponentDialog):
    def __init__(self, user_state: UserState):
        super(ConsultarDisponibilidadeDialog, self).__init__("ConsultarDisponibilidadeDialog")
        
        self.user_state = user_state

        self.add_dialog(ChoicePrompt(ChoicePrompt.__name__))
        self.add_dialog(TextPrompt(TextPrompt.__name__))
        self.add_dialog(DateTimePrompt(DateTimePrompt.__name__))

        self.add_dialog(
            WaterfallDialog(
                "ConsultarDisponibilidadeDialog",
                [
                    self.prompt_tipo_reserva_step,
                    self.prompt_local_step,
                    self.prompt_data_step,
                    self.process_disponibilidade_step
                ]
            )
        )

        self.initial_dialog_id = "ConsultarDisponibilidadeDialog"

    async def prompt_tipo_reserva_step(self, step_context: WaterfallStepContext):
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Você deseja consultar disponibilidade de Hotel ou Voo?"),
            choices=[Choice("Hotel"), Choice("Voo")],
            retry_prompt=MessageFactory.text("Por favor, escolha entre 'Hotel' ou 'Voo'.")
        )
        return await step_context.prompt(ChoicePrompt.__name__, prompt_option)

    async def prompt_local_step(self, step_context: WaterfallStepContext):
        step_context.values["tipo_reserva"] = step_context.result.value.lower()
        if step_context.values["tipo_reserva"] == "hotel":
            prompt_text = "Para qual cidade você deseja consultar disponibilidade de hotel?"
        else:
            prompt_text = "Para qual cidade de destino você deseja consultar disponibilidade de voo?"
        prompt_option = PromptOptions(
            prompt=MessageFactory.text(prompt_text),
            retry_prompt=MessageFactory.text("Desculpe, não entendi. Informe a cidade.")
        )
        return await step_context.prompt(TextPrompt.__name__, prompt_option)

    async def prompt_data_step(self, step_context: WaterfallStepContext):
        step_context.values["local"] = step_context.result
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Para qual data você deseja consultar a disponibilidade? (ex: 25/12/2025)"),
            retry_prompt=MessageFactory.text("Por favor, informe uma data válida.")
        )
        return await step_context.prompt(DateTimePrompt.__name__, prompt_option)

    async def process_disponibilidade_step(self, step_context: WaterfallStepContext):
        data = step_context.result[0].value if step_context.result else None
        tipo_reserva = step_context.values["tipo_reserva"]
        local = step_context.values["local"]

        disponibilidade = True

        if disponibilidade:
            resposta = f"Há disponibilidade de {tipo_reserva} em {local} para a data {data}."
        else:
            resposta = f"Não há disponibilidade de {tipo_reserva} em {local} para a data {data}."

        await step_context.context.send_activity(MessageFactory.text(resposta))
        return await step_context.end_dialog()