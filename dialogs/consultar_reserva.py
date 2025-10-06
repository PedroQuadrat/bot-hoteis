from botbuilder.dialogs import ComponentDialog
from botbuilder.core import UserState, MessageFactory
from botbuilder.dialogs.prompts import ChoicePrompt, PromptOptions, TextPrompt
from botbuilder.dialogs import WaterfallDialog, WaterfallStepContext
from botbuilder.dialogs.choices import Choice

class ConsultarReservaDialog(ComponentDialog):
    def __init__(self, user_state: UserState):
        super(ConsultarReservaDialog, self).__init__("ConsultarReservaDialog")
        
        self.user_state = user_state
        
        # Prompts para tipo de reserva e código da reserva
        self.add_dialog(ChoicePrompt(ChoicePrompt.__name__))
        self.add_dialog(TextPrompt(TextPrompt.__name__))
        
        self.add_dialog(
            WaterfallDialog(
                "ConsultarReservaDialog",
                [
                    self.prompt_tipo_reserva_step,
                    self.prompt_codigo_reserva_step,
                    self.process_reserva_step
                ]
            )
        )
        
        self.initial_dialog_id = "ConsultarReservaDialog"
        
    async def prompt_tipo_reserva_step(self, step_context: WaterfallStepContext):
        message = MessageFactory.text("Qual tipo de reserva deseja consultar?")
        prompt_option = PromptOptions(
            prompt=message,
            choices=[Choice("Hotel"), Choice("Voo")],
            retry_prompt=MessageFactory.text("Por favor, escolha entre 'Hotel' ou 'Voo'.")
        )
        return await step_context.prompt(ChoicePrompt.__name__, prompt_option)
        
    async def prompt_codigo_reserva_step(self, step_context: WaterfallStepContext):
        step_context.values["tipo_reserva"] = step_context.result.value.lower()
        message = MessageFactory.text(f"Digite o código da reserva de {step_context.result.value}:")
        prompt_option = PromptOptions(
            prompt=message,
            retry_prompt=MessageFactory.text("Desculpe, não entendi. Digite o código da reserva:")
        )
        return await step_context.prompt(TextPrompt.__name__, prompt_option)
        
    async def process_reserva_step(self, step_context: WaterfallStepContext):
        tipo_reserva = step_context.values["tipo_reserva"]
        codigo_reserva = step_context.result

        resultado =  f"disponivel"

        if resultado:
            resposta = f"Reserva encontrada: {resultado}"
        else:
            resposta = f"Reserva de {tipo_reserva} com código '{codigo_reserva}' não encontrada."

        await step_context.context.send_activity(MessageFactory.text(resposta))
        return await step_context.end_dialog()