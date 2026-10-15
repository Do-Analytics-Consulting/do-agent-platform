# Flow control actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/flowcontrol

Flow control is the act of controlling the order in which actions and subflows run. Power Automate enables you to implement flow control through the flow control actions. In conjunction with the safe stop capability available in the Power Automate portal, you can trigger the **If safe stop is requested** action in the desktop flow run details page or directly within the flow designer for debugging purposes. This action enables controlled termination of a running flow. For more information, see Safe stop. To intentionally raise user-defined errors during a desktop flow's execution, you can use

Ações: 14

## If safe stop requested

Checks whether safe stop is requested for the specific flow.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Stop the flow | N/A | Boolean value | False | Indicates whether the flow's execution should be terminated after the completion of the specific block of actions or if the execution should continue. Note that if you choose to continue execution, y… |

## Comment

User comment.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Comment | Yes | Text value |  | User comment |

## End

Signifies the end of a block.

## End region

Marks the end of a group of actions.

## Exit subflow

Exits current subflow and returns to the point it was called from.

## Get last error

Retrieves the last error that occurred in the flow.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Clear error | N/A | Boolean value | False | After the action stores the error in the variable, it clears the error so that the next time the action retrieves an error, it doesn't retrieve the same error value |

Produz: `LastError` (Error)

## Go to

Transfers the flow of execution to another point, indicated by a label.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Go to label | No | Text value |  | Label in the flow |

## Label

Acts as the destination of a 'go to' statement. From version 2.46 and later, you can use labels in a different scope than the corresponding **Go to** action (for example, in a conditional block), except error blocks, loops, and other subflows.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Label name | No | Text value |  | Label in the program |

## Throw custom error

Raises a user-defined error by using a specified error name and message. By using this action, the flow can intentionally trigger a custom exception during runtime. You must place this action inside an **On block error** action, where you configure and handle its corresponding custom error entry.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Error name | No | Text value | None | The name of the custom error. |
| Error message | No | Text value | None | The description of the custom error. |

## On block error

Marks the beginning of a block to handle actions errors.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Name | No | Text value |  | The name of the Exception Block for Visual purposes only. |
| Retry policy | N/A | None, Fixed, Exponential | None | The rules based on which retries are performed. Delays are estimated in seconds. |
| Handle flow terminating errors | N/A | Boolean value | False | Expand the scope of error handling, also capturing logical errors in the flow, such as dividing a number by zero or trying to access an item from an out of bounds position. |

## Region

Marks the beginning of a group of actions.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Name | Yes | Text value |  | The name of the region. |

## Run subflow

Runs a subflow and specifies any required arguments. In the context menu of the **Run subflow** action, the option ‘Go to subflow’ allows you to quickly navigate to the selected subflow tab in the flow designer.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Subflow name | No | Subflow |  | The name of the subflow to call |
| Input as expression | N/A | Boolean value | False | Define whether the input should be handled as an expression. If enabled, use variables and expressions to dynamically determine the subflow during runtime. |

## Stop flow

Terminates the flow.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| End flow | No | Successfully, With error message | Successfully | Terminate the execution of the flow, either successfully or with an error |
| Error message | No | Text value |  | The error message to return to the flow caller upon exit |

## Wait

Suspends the execution of the flow for a specified number of seconds.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Duration | No | Numeric value |  | Time duration in seconds |
