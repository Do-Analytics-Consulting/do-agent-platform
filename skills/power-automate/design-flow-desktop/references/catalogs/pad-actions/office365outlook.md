# Office 365 Outlook

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/office365outlook

The Office 365 Outlook group of actions allows the utilization of the Office 365 Outlook connector from within desktop flows, alleviating the need to create a cloud flow in order to use its actions. This connector is the same as the one used across Power Automate cloud flows, Power Apps, and Logic Apps. It uses the same parameters and returns the same type of data.

Ações: 2

## Add a fixed number of attachments

In the **Attachments** window, there's already an item existing in the list. Select **More** to configure it to contain the desired attachment. :::image type="content" source="media\office365outlook\send-an-email-v2-action-attachments-window.png" alt-text="Screenshot of the Attachments window."::: Modify the **Name** property with the name of the file to be attached. Update **ContentBytes** to reference the binary data representing the file. > [!NOTE] > Notice how the `%BinaryData%` variable is

## Add a dynamic number of attachments

When you aren't aware of the total number of file attachments you want to include in an email, use the following approach: - Create a new list. This list contains the attachments to be sent. - A custom object must be used to represent each file attachment. Each custom object must have the two properties comprising an attachment, **'Name'** and **'ContentBytes'**. - Once the list is complete, you must pass it as an input to the **Attachments** property of the **Office 365 Outlook** action.
