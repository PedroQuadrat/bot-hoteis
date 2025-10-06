from botbuilder.dialogs import ComponentDialog
from botbuilder.core import UserState, MessageFactory
from botbuilder.dialogs.prompts import TextPrompt, NumberPrompt, DateTimePrompt, PromptOptions
from botbuilder.dialogs import WaterfallDialog, WaterfallStepContext

class ReservarHotelDialog(ComponentDialog):
    def __init__(self, user_state: UserState):
        super(ReservarHotelDialog, self).__init__("ReservarHotelDialog")
        
        self.user_state = user_state

        self.add_dialog(TextPrompt(TextPrompt.__name__))
        self.add_dialog(NumberPrompt(NumberPrompt.__name__))
        self.add_dialog(DateTimePrompt(DateTimePrompt.__name__))

        self.add_dialog(
            WaterfallDialog(
                "ReservarHotelDialog",
                [
                    self.prompt_cidade_step,
                    self.prompt_data_entrada_step,
                    self.prompt_data_saida_step,
                    self.prompt_numero_hospedes_step,
                    self.process_reserva_step
                ]
            )
        )

        self.initial_dialog_id = "ReservarHotelDialog"

    async def prompt_cidade_step(self, step_context: WaterfallStepContext):
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Para qual cidade você deseja reservar o hotel?"),
            retry_prompt=MessageFactory.text("Por favor, informe a cidade para a reserva.")
        )
        return await step_context.prompt(TextPrompt.__name__, prompt_option)

    async def prompt_data_entrada_step(self, step_context: WaterfallStepContext):
        step_context.values["cidade"] = step_context.result
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Qual a data de entrada? (ex: 25/12/2025)"),
            retry_prompt=MessageFactory.text("Por favor, informe uma data de entrada válida.")
        )
        return await step_context.prompt(DateTimePrompt.__name__, prompt_option)

    async def prompt_data_saida_step(self, step_context: WaterfallStepContext):
        step_context.values["data_entrada"] = step_context.result[0].value if step_context.result else None
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Qual a data de saída? (ex: 28/12/2025)"),
            retry_prompt=MessageFactory.text("Por favor, informe uma data de saída válida.")
        )
        return await step_context.prompt(DateTimePrompt.__name__, prompt_option)

    async def prompt_numero_hospedes_step(self, step_context: WaterfallStepContext):
        step_context.values["data_saida"] = step_context.result[0].value if step_context.result else None
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Para quantas pessoas será a reserva?"),
            retry_prompt=MessageFactory.text("Por favor, informe um número válido de hóspedes.")
        )
        return await step_context.prompt(NumberPrompt.__name__, prompt_option)

    async def process_reserva_step(self, step_context: WaterfallStepContext):
        step_context.values["hospedes"] = step_context.result
        cidade = step_context.values["cidade"]
        data_entrada = step_context.values["data_entrada"]
        data_saida = step_context.values["data_saida"]
        hospedes = step_context.values["hospedes"]

        reserva = True

        if reserva:
            resposta = (
                f"Reserva realizada com sucesso!\n"
                f"Hotel em {cidade} de {data_entrada} até {data_saida} para {hospedes} pessoa(s)."
            )
        else:
            resposta = "Não foi possível realizar a reserva. Tente novamente mais tarde."

        await step_context.context.send_activity(MessageFactory.text(resposta))
        return await step_context.end_dialog()