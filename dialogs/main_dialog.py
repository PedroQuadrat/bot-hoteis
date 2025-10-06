from botbuilder.dialogs import ComponentDialog, DialogSet, DialogTurnStatus
from botbuilder.core import UserState, MessageFactory, TurnContext
from botbuilder.dialogs import WaterfallDialog, WaterfallStepContext

from dialogs.consultar_reserva import ConsultarReservaDialog
from dialogs.consultar_disponibilidade import ConsultarDisponibilidadeDialog
from dialogs.reservar_hotel import ReservarHotelDialog
from dialogs.reservar_voo import ReservarVooDialog

from botbuilder.dialogs.prompts import ChoicePrompt, PromptOptions
from botbuilder.dialogs.choices import Choice

class MainDialog(ComponentDialog):
    def __init__(self, user_state: UserState):
        super(MainDialog, self).__init__("MainDialog")

        self.user_state = user_state

        self.add_dialog(ChoicePrompt(ChoicePrompt.__name__))
        self.add_dialog(ConsultarReservaDialog(user_state))
        self.add_dialog(ConsultarDisponibilidadeDialog(user_state))
        self.add_dialog(ReservarHotelDialog(user_state))
        self.add_dialog(ReservarVooDialog(user_state))

        self.add_dialog(
            WaterfallDialog(
                "MainDialog",
                [
                    self.menu_step,
                    self.route_step
                ]
            )
        )

        self.initial_dialog_id = "MainDialog"

    async def menu_step(self, step_context: WaterfallStepContext):
        prompt_options = PromptOptions(
            prompt=MessageFactory.text("Olá! O que você deseja fazer?"),
            choices=[
                Choice("Consultar Reserva"),
                Choice("Consultar Disponibilidade"),
                Choice("Reservar Hotel"),
                Choice("Reservar Voo")
            ],
            retry_prompt=MessageFactory.text("Por favor, escolha uma opção válida.")
        )
        return await step_context.prompt(ChoicePrompt.__name__, prompt_options)

    async def route_step(self, step_context: WaterfallStepContext):
        escolha = step_context.result.value

        if escolha == "Consultar Reserva":
            return await step_context.begin_dialog("ConsultarReservaDialog")
        elif escolha == "Consultar Disponibilidade":
            return await step_context.begin_dialog("ConsultarDisponibilidadeDialog")
        elif escolha == "Reservar Hotel":
            return await step_context.begin_dialog("ReservarHotelDialog")
        elif escolha == "Reservar Voo":
            return await step_context.begin_dialog("ReservarVooDialog")
        else:
            await step_context.context.send_activity(
                MessageFactory.text("Opção não reconhecida. Encerrando o diálogo.")
            )
            return await step_context.end_dialog()