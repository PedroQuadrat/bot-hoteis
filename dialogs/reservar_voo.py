from botbuilder.dialogs import ComponentDialog
from botbuilder.core import UserState, MessageFactory
from botbuilder.dialogs.prompts import TextPrompt, NumberPrompt, DateTimePrompt, PromptOptions
from botbuilder.dialogs import WaterfallDialog, WaterfallStepContext

class ReservarVooDialog(ComponentDialog):
    def __init__(self, user_state: UserState):
        super(ReservarVooDialog, self).__init__("ReservarVooDialog")
        
        self.user_state = user_state

        self.add_dialog(TextPrompt(TextPrompt.__name__))
        self.add_dialog(NumberPrompt(NumberPrompt.__name__))
        self.add_dialog(DateTimePrompt(DateTimePrompt.__name__))

        self.add_dialog(
            WaterfallDialog(
                "ReservarVooDialog",
                [
                    self.prompt_origem_step,
                    self.prompt_destino_step,
                    self.prompt_data_ida_step,
                    self.prompt_numero_passageiros_step,
                    self.process_reserva_step
                ]
            )
        )

        self.initial_dialog_id = "ReservarVooDialog"

    async def prompt_origem_step(self, step_context: WaterfallStepContext):
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Qual a cidade de origem do voo?"),
            retry_prompt=MessageFactory.text("Por favor, informe a cidade de origem.")
        )
        return await step_context.prompt(TextPrompt.__name__, prompt_option)

    async def prompt_destino_step(self, step_context: WaterfallStepContext):
        step_context.values["origem"] = step_context.result
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Qual a cidade de destino do voo?"),
            retry_prompt=MessageFactory.text("Por favor, informe a cidade de destino.")
        )
        return await step_context.prompt(TextPrompt.__name__, prompt_option)

    async def prompt_data_ida_step(self, step_context: WaterfallStepContext):
        step_context.values["destino"] = step_context.result
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Qual a data do voo? (ex: 25/12/2025)"),
            retry_prompt=MessageFactory.text("Por favor, informe uma data válida para o voo.")
        )
        return await step_context.prompt(DateTimePrompt.__name__, prompt_option)

    async def prompt_numero_passageiros_step(self, step_context: WaterfallStepContext):
        step_context.values["data_voo"] = step_context.result[0].value if step_context.result else None
        prompt_option = PromptOptions(
            prompt=MessageFactory.text("Para quantas pessoas será a reserva do voo?"),
            retry_prompt=MessageFactory.text("Por favor, informe um número válido de passageiros.")
        )
        return await step_context.prompt(NumberPrompt.__name__, prompt_option)

    async def process_reserva_step(self, step_context: WaterfallStepContext):
        step_context.values["passageiros"] = step_context.result
        origem = step_context.values["origem"]
        destino = step_context.values["destino"]
        data_voo = step_context.values["data_voo"]
        passageiros = step_context.values["passageiros"]

        reserva = True

        if reserva:
            resposta = (
                f"Reserva de voo realizada com sucesso!\n"
                f"Origem: {origem}\nDestino: {destino}\nData: {data_voo}\nPassageiros: {passageiros}"
            )
        else:
            resposta = "Não foi possível realizar a reserva do voo. Tente novamente mais tarde."

        await step_context.context.send_activity(MessageFactory.text(resposta))
        return await step_context.end_dialog()