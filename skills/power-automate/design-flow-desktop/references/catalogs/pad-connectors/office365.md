# Office 365 Outlook

Fonte: https://learn.microsoft.com/en-us/connectors/office365/

Ações: 85. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Assign a category to multiple emails

This operation assigns an Outlook category to multiple emails.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| messageIds | messageIds | True | array of string |  |
| Category Name | categoryName | True | string | Category Name |

Retorna: Body BatchOperationResult

## Assigns an Outlook category

This operation assigns an Outlook category to an email.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Message Id. |
| Category | category | True | string | Category |

## Create contact (V2)

This operation creates a new contact in a contacts folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Select a contacts folder |
| Id | id |  | string | The contact's unique identifier. |
| Parent folder id | parentFolderId |  | string | The ID of the contact's parent folder |
| Birthday | birthday |  | date-time | The contact's birthday |
| File as | fileAs |  | string | The name the contact is filed under |
| Display Name | displayName |  | string | The contact's display name |
| Given name | givenName | True | string | The contact's given name |
| Initials | initials |  | string | The contact's initials |
| Middle name | middleName |  | string | The contact's middle name |
| Nickname | nickName |  | string | The contact's nickname |
| Surname | surname |  | string | The contact's surname |
| Title | title |  | string | The contact's title |
| Generation | generation |  | string | The contact's generation |
| name | name |  | string |  |
| address | address |  | email |  |
| IM addresses | imAddresses |  | array of string | The contact's instant messaging (IM) addresses |
| JobTitle | jobTitle |  | string | The contact's job title |
| Company name | companyName |  | string | The name of the contact's company |
| Department | department |  | string | The contact's department |
| Office location | officeLocation |  | string | The location of the contact's office |
| Profession | profession |  | string | The contact's profession |
| Business home page | businessHomePage |  | string | The business home page of the contact |
| Assistant name | assistantName |  | string | The name of the contact's assistant |
| Manager | manager |  | string | The name of the contact's manager |
| Home phones | homePhones | True | array of string | The contact's home phone numbers |
| Business phones | businessPhones |  | array of string | The contact's business phone numbers |
| Mobile phone | mobilePhone |  | string | The contact's mobile phone number |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Yomi company name | yomiCompanyName |  | string | The phonetic Japanese company name of the contact |
| Yomi given name | yomiGivenName |  | string | The phonetic Japanese given name (first name) of the contact |
| Yomi surname | yomiSurname |  | string | The phonetic Japanese surname (last name) of the contact |
| Categories | categories |  | array of string | The categories associated with the contact |
| Change key | changeKey |  | string | Identifies the version of the event object |
| Created time | createdDateTime |  | date-time | The time the contact was created |
| Last modified time | lastModifiedDateTime |  | date-time | The time the contact was modified |

Retorna: Contact Body ContactResponse_V2

## Create contact [DEPRECATED]

This action has been deprecated. Please use Create contact (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | table | True | string | Select a contacts folder |
| Id | Id |  | string | The contact's unique identifier. |
| Parent folder id | ParentFolderId |  | string | The ID of the contact's parent folder |
| Birthday | Birthday |  | date-time | The contact's birthday |
| File as | FileAs |  | string | The name the contact is filed under |
| Display Name | DisplayName |  | string | The contact's display name |
| Given name | GivenName | True | string | The contact's given name |
| Initials | Initials |  | string | The contact's initials |
| Middle name | MiddleName |  | string | The contact's middle name |
| Nickname | NickName |  | string | The contact's nickname |
| Surname | Surname |  | string | The contact's surname |
| Title | Title |  | string | The contact's title |
| Generation | Generation |  | string | The contact's generation |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| IM addresses | ImAddresses |  | array of string | The contact's instant messaging (IM) addresses |
| JobTitle | JobTitle |  | string | The contact's job title |
| Company name | CompanyName |  | string | The name of the contact's company |
| Department | Department |  | string | The contact's department |
| Office location | OfficeLocation |  | string | The location of the contact's office |
| Profession | Profession |  | string | The contact's profession |
| Business home page | BusinessHomePage |  | string | The business home page of the contact |
| Assistant name | AssistantName |  | string | The name of the contact's assistant |
| Manager | Manager |  | string | The name of the contact's manager |
| Home phones | HomePhones | True | array of string | The contact's home phone numbers |
| Business phones | BusinessPhones |  | array of string | The contact's business phone numbers |
| Mobile phone | MobilePhone1 |  | string | The contact's mobile phone number |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Yomi company name | YomiCompanyName |  | string | The phonetic Japanese company name of the contact |
| Yomi given name | YomiGivenName |  | string | The phonetic Japanese given name (first name) of the contact |
| Yomi surname | YomiSurname |  | string | The phonetic Japanese surname (last name) of the contact |
| Categories | Categories |  | array of string | The categories associated with the contact |
| Change key | ChangeKey |  | string | Identifies the version of the event object |
| Created time | DateTimeCreated |  | date-time | The time the contact was created |
| Last modified time | DateTimeLastModified |  | date-time | The time the contact was modified |

Retorna: Contact response Body ContactResponse

## Create event (V1) [DEPRECATED]

This action has been deprecated. Please use Create event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | Id |  | string | The Event's unique identifier |
| Response | Response |  | string |  |
| Time | Time |  | date-time |  |
| Type | Type |  | string |  |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| ContentType | ContentType |  | string |  |
| Content | Content |  | string |  |
| Body preview | BodyPreview |  | string | The preview of the message associated with the event |
| Categories | Categories |  | array of string | The categories associated with the event |
| Change key | ChangeKey |  | string | This property identifies the version of the event object. Every time the event is changed, ChangeKey changes as well. |
| Created time | DateTimeCreated |  | date-time | The date and time that the event was created |
| Last modified time | DateTimeLastModified |  | date-time | The date and time that the event was last modified |
| End time | End | True | date-time | The end time of the event |
| End time zone | EndTimeZone |  | string | This property specifies the time zone of the meeting end time. The value must be as defined in Windows (example: 'Pacific Standard Time'). |
| Has attachments? | HasAttachments |  | boolean | Set to true if the event has attachments |
| Event Unique ID | ICalUId |  | string | A unique identifier that is shared by all instances of an event across different calendars |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Is cancelled? | IsCancelled |  | boolean | Set to true if the event has been canceled |
| Is Organizer | IsOrganizer |  | boolean | Set to true if the message sender is also the organizer |
| DisplayName | DisplayName |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Altitude | Altitude |  | double |  |
| Latitude | Latitude |  | double |  |
| Longitude | Longitude |  | double |  |
| Accuracy | Accuracy |  | double |  |
| AltitudeAccuracy | AltitudeAccuracy |  | double |  |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| Type | Type |  | string |  |
| Interval | Interval |  | integer |  |
| Month | Month |  | integer |  |
| DayOfMonth | DayOfMonth |  | integer |  |
| DaysOfWeek | DaysOfWeek |  | array of string |  |
| FirstDayOfWeek | FirstDayOfWeek |  | string |  |
| Index | Index |  | string |  |
| Type | Type |  | string |  |
| StartDate | StartDate |  | date-time |  |
| EndDate | EndDate |  | date-time |  |
| NumberOfOccurrences | NumberOfOccurrences |  | integer |  |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |
| Response | Response |  | string |  |
| Time | Time |  | date-time |  |
| Series master id | SeriesMasterId |  | string | Unique identifier for Series Master event type |
| Show as | ShowAs |  | string | Shows as free or busy |
| Start time | Start | True | date-time | The start time of the event |
| Start time zone | StartTimeZone |  | string | This property specifies the time zone of the meeting start time. The value must be as defined in Windows (example: 'Pacific Standard Time'). |
| Subject | Subject | True | string | Event subject |
| Type | Type |  | string | The event type: Single Instance, Occurrence, Exception, or Series Master |
| Web link | WebLink |  | uri | The preview of the message associated with the event |
| Reason | Reason |  | string | The reason property used by O365 sync events protocol, will be 'deleted' if its a deleted event. |

Retorna: Connector specific calendar event model class for the backend Body CalendarEventBackend

## Create event (V2) [DEPRECATED]

This action has been deprecated. Please use Create event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Subject | Subject | True | string | Event subject |
| Start time | Start | True | date-time | Start time of the event (example: '2016-11-01T14:30:00Z') |
| End time | End | True | date-time | End time of the event (example: '2016-11-01T15:30:00Z') |
| Time zone | TimeZone |  | string | Time zone of the event |
| Required attendees | RequiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | OptionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | Body |  | string | Body of the message associated with the event |
| Is HTML | IsHtml |  | boolean | Set to true if the body is Html |
| Location | Location |  | string | Location of the event |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | Recurrence |  | string | The recurrence pattern for the event |
| Recurrence end time | RecurrenceEnd |  | date-time | End time of the recurrence |
| Number of occurrences | NumberOfOccurrences |  | integer | How many times to repeat the event |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Show as | ShowAs |  | string | Status to show during the event |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |

Retorna: Connector specific calendar event model class for the client Body CalendarEventClientReceiveStringEnums

## Create event (V3) [DEPRECATED]

This action has been deprecated. Please use Create event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Subject | Subject | True | string | Event subject |
| Start time | Start | True | date-time | Start time of the event (example: '2016-11-01T14:30:00Z') |
| End time | End | True | date-time | End time of the event (example: '2016-11-01T15:30:00Z') |
| Time zone | TimeZone |  | string | Time zone of the event |
| Required attendees | RequiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | OptionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | Body |  | html | Body of the message associated with the event |
| Location | Location |  | string | Location of the event |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | Recurrence |  | string | The recurrence pattern for the event |
| Recurrence end time | RecurrenceEnd |  | date-time | End time of the recurrence |
| Number of occurrences | NumberOfOccurrences |  | integer | How many times to repeat the event |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Show as | ShowAs |  | string | Status to show during the event |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |

Retorna: Connector specific calendar event model class for the client Body CalendarEventClientReceiveStringEnums

## Create event (V4)

This operation creates a new event in a calendar.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Subject | subject | True | string | Event subject |
| Start time | start | True | date-no-tz | Start time of the event (example: '2017-08-29T04:00:00') |
| End time | end | True | date-no-tz | End time of the event (example: '2017-08-29T05:00:00') |
| Time zone | timeZone | True | string | Time zone of the event |
| Required attendees | requiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | optionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | resourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | body |  | html | Body of the message associated with the event |
| Categories | categories |  | array of string | The categories associated with the event |
| Location | location |  | string | Location of the event |
| Importance | importance |  | string | The importance of the event: low, normal, or high |
| Is all day event? | isAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | recurrence |  | string | The recurrence pattern for the event: none, daily, weekly, monthly or yearly |
| Selected days of week | selectedDaysOfWeek |  | array of string | Days of week for weekly recurrence |
| Recurrence end date | recurrenceEnd |  | date | End Date of the recurrence |
| Number of occurrences | numberOfOccurences |  | integer | How many times to repeat the event |
| Reminder | reminderMinutesBeforeStart |  | integer | Time in minutes before event start to remind |
| Is reminder on | isReminderOn |  | boolean | Set to true if an alert is set to remind the user of the event. |
| Show as | showAs |  | string | Status to show during the event: free, tentative, busy, oof, workingElsewhere or unknown |
| Response requested | responseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |
| Sensitivity | sensitivity |  | string | The possible values are: normal, personal, private, confidential |

Retorna: Connector specific calendar event model class for the client with Graph API Body GraphCalendarEventClientReceive

## Delete contact (V2)

This operation deletes a contact from a contacts folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Select a contacts folder |
| Id | id | True | string | Unique identifier of contact to delete |

## Delete contact [DEPRECATED]

This action has been deprecated. Please use Delete contact (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | table | True | string | Select a contacts folder |
| Id | id | True | string | Unique identifier of contact to delete |

## Delete email (V2)

This operation deletes an email by id.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to delete. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to delete mail from. |

## Delete email [DEPRECATED]

This action has been deprecated. Please use Delete email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to delete. |

## Delete event (V2)

This operation deletes an event in a calendar.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | calendar | True | string | Select a calendar |
| Id | event | True | string | Select an event |

## Delete event [DEPRECATED]

This action has been deprecated. Please use Delete event (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | id | True | string | Select an event |

## Draft an email message

This operation drafts an email message.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | html | Specify the body of the mail |
| From (Send as) | From |  | email | Email address to send mail from (requires "Send as" or "Send on behalf of" permission for that mailbox). For more info on granting permissions please refer https://docs.microsoft.com/office365/admin/… |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |
| Message Id | messageId |  | string | Message Id. |
| Draft Type | draftType |  | string | Draft Type. |
| Comment | comment |  | string | Draft Comment |

Retorna: Received message from outlook rest api Body OutlookReceiveMessage

## Export email (V2)

Export the content of the email in the EML file format.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to export. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to export from. |

Retorna: response binary

## Export email [DEPRECATED]

This action has been deprecated. Please use Export email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to export. |

Retorna: response binary

## Find meeting times (V2)

Find meeting time suggestions based on organizer, attendee availability, and time or location constraints

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Required attendees | RequiredAttendees |  | string | List of semicolon separated email addresses |
| Optional attendees | OptionalAttendees |  | string | List of semicolon separated email addresses |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Meeting duration | MeetingDuration |  | integer | Duration of the meeting in minutes |
| Start time | Start |  | date-time | Start time for meeting time suggestions |
| End time | End |  | date-time | End time for meeting time suggestions |
| Max Candidates | MaxCandidates |  | integer | The maximum number of meeting suggestions to return in the response |
| Minimum Attendee Percentage | MinimumAttendeePercentage |  | string | The minimum required confidence for a time slot to be returned in the response |
| Is Organizer Optional? | IsOrganizerOptional |  | boolean | true if the organizer doesn't have to attend. The default is false |
| Activity Domain | ActivityDomain |  | string | Work, Personal, Unrestricted, or Unknown |

Retorna: `Empty Suggestions Reason` (string), `Meeting Time Suggestions` (MeetingTimeSuggestions_V2)

## Find meeting times [DEPRECATED]

This action has been deprecated. Please use Find meeting times (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Required attendees | RequiredAttendees |  | string | List of semicolon separated email addresses |
| Optional attendees | OptionalAttendees |  | string | List of semicolon separated email addresses |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Meeting duration | MeetingDuration |  | integer | Duration of the meeting in minutes |
| Start time | Start |  | date-time | Start time for meeting time suggestions |
| End time | End |  | date-time | End time for meeting time suggestions |
| Max Candidates | MaxCandidates |  | integer | The maximum number of meeting suggestions to return in the response |
| Minimum Attendee Percentage | MinimumAttendeePercentage |  | string | The minimum required confidence for a time slot to be returned in the response |
| Is Organizer Optional? | IsOrganizerOptional |  | boolean | true if the organizer doesn't have to attend. The default is false |
| Activity Domain | ActivityDomain |  | string | Work, Personal, Unrestricted, or Unknown |

Retorna: `Empty Suggestions Reason` (string), `Meeting Time Suggestions` (MeetingTimeSuggestions)

## Flag email (V2)

This operation updates an email flag.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be flagged. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to update mail. |
| Flag Status | flagStatus |  | string | Flag status |

## Flag email [DEPRECATED]

This action has been deprecated. Please use Flag email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be flagged. |

## Forward an email (V2)

Forward an email.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | message_id | True | string | Id of the message to forward. (You can use 'Message Id' from trigger or 'Get Emails' action output) |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to forward mail from. |
| Comment | Comment |  | string | Comment |
| To | ToRecipients | True | string | Semicolon separated list of recipients to forward the message to |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | Select if you want to extract Sensitivity label ( false, true). |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

## Forward an email [DEPRECATED]

This action has been deprecated. Please use Forward an email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | message_id | True | string | Id of the message to forward. |
| Comment | Comment |  | string | Comment |
| To | ToRecipients | True | string | Semicolon separated list of recipients to forward the message to |

## Get Attachment (V2)

This operation gets an email attachment by id.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email. |
| Attachement Id | attachmentId | True | string | Id of the attachment to download. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to retrieve attachment from. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | Select if you want to extract Sensitivity label ( false, true). |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: `Id` (string), `Name` (string), `Content Type` (string), `Size` (integer), `Content Bytes` (byte), `Is Inline` (boolean), `Last Modified DateTime` (date-time), `Content Id` (string), `sensitivityLabelInfo` (array of sensitivityLabelMeta…)

## Get attachment [DEPRECATED]

This action has been deprecated. Please use Get Attachment (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email. |
| Attachment Id | attachmentId | True | string | Id of the attachment to download. |

Retorna: response binary

## Get calendar view of events (V2) [DEPRECATED]

This action has been deprecated. Please use Get calendar view of events (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar Id | calendarId | True | string | Select a calendar |
| Start Time | startDateTimeOffset | True | string | Start time (example: '2017-01-01T08:00:00-07:00') |
| End Time | endDateTimeOffset | True | string | End time (example: '2017-02-01T08:00:00-07:00') |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |
| Search | search |  | string | Search text for matching event body and subject |

Retorna: Entity list response Body EntityListResponse[CalendarEventClientReceiveStringEnums]

## Get calendar view of events (V3)

This operation gets all events (including instances of recurrences) in a calendar using Graph API. Recurrence property is null in this case.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar Id | calendarId | True | string | Select a calendar |
| Start Time | startDateTimeUtc | True | string | Start time in UTC (example: '2017-01-01T08:00:00') |
| End Time | endDateTimeUtc | True | string | End time in UTC (example: '2017-02-01T08:00:00') |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |
| Search | search |  | string | Search text for matching event body and subject |

Retorna: Entity list response Body EntityListResponse[GraphCalendarEventClientReceive]

## Get calendar view of events [DEPRECATED]

This action has been deprecated. Please use Get calendar view of events (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar Id | calendarId | True | string | Select a calendar. |
| Start Time | startDateTimeOffset | True | string | Start time (example: '2017-01-01T08:00:00-07:00'). |
| End Time | endDateTimeOffset | True | string | End time (example: '2017-02-01T08:00:00-07:00'). |

Retorna: Response containing a list and next link Body PaginatedListResponse[CalendarEventClientReceiveStringEnums]

## Get calendars (V2)

This operation lists available calendars.

Retorna: `value` (array of object), `ID` (string), `Name` (string), `owner` (EmailAddress_V2)

## Get calendars [DEPRECATED]

This action has been deprecated. Please use Get calendars (V2) instead.

Retorna: Entity list response Body EntityListResponse[Table]

## Get contact (V2)

This operation gets a specific contact from a contacts folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Select a contacts folder |
| Item id | id | True | string | Unique identifier of a contact to retrieve |

Retorna: Contact Body ContactResponse_V2

## Get contact [DEPRECATED]

This action has been deprecated. Please use Get contact (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | table | True | string | Select a contacts folder |
| Item id | id | True | string | Unique identifier of a contact to retrieve |

Retorna: Contact response Body ContactResponse

## Get contact folders (V2)

This operation lists available contacts folders using Graph API

Retorna: Entity list response Body EntityListResponse[GraphContactFolder]

## Get contact folders [DEPRECATED]

This action has been deprecated. Please use Get contact folders (V2) instead.

Retorna: Entity list response Body EntityListResponse[Table]

## Get contacts (V2)

This operation gets contacts from a contacts folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Unique identifier of the contacts folder to retrieve |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: Entity list response Body EntityListResponse[ContactResponse]_V2

## Get contacts [DEPRECATED]

This action has been deprecated. Please use Get contacts (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | table | True | string | Unique identifier of the contacts folder to retrieve |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: Entity list response Body EntityListResponse[ContactResponse]

## Get email (V2)

This operation gets an email by id.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to retrieve mail from. |
| Include Attachments | includeAttachments |  | boolean | If set to true, attachments content will also be retrieved along with the email. |
| Internet Message Id | internetMessageId |  | string | Internet Message Id. |
| Extract Sensitivity Label | extractSensitivityLabel |  | string | Select if you want to extract Sensitivity label ( "false", "true"). |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | string | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: Graph Client Receive Email Message Body GraphClientReceiveMessage

## Get email [DEPRECATED]

This action has been deprecated. Please use Get email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to retrieve mail from. |
| Include Attachments | includeAttachments |  | boolean | If set to true, attachments content will also be retrieved along with the email. |
| Internet Message Id | internetMessageId |  | string | Internet Message Id. |

Retorna: Receive Email Message Body ClientReceiveMessage

## Get emails (V2) [DEPRECATED]

This action has been deprecated. Please use Get emails (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder | folderPath |  | string | Mail folder to retrieve emails from (default: 'Inbox'). |
| To | to |  | email | Recipient email addresses separated by semicolons (If any match, the trigger will run). |
| CC | cc |  | email | CC recipient email addresses separated by semicolons (If any match, the trigger will run). |
| To or CC | toOrCc |  | email | To or CC recipient email addresses separated by semicolons (If any match, the trigger will run). |
| From | from |  | email | Sender email addresses separated by semicolons (If any match, the trigger will run). |
| Importance | importance |  | string | Importance of the email (Any, High, Normal, Low). |
| Only with Attachments | fetchOnlyWithAttachment |  | boolean | If set to true, only emails with an attachment will be retrieved. Emails without any attachments will be skipped. If set to false, all emails will be retrieved. |
| Subject Filter | subjectFilter |  | string | String to look for in the subject line. |
| Fetch Only Unread Messages | fetchOnlyUnread |  | boolean | Retrieve only unread emails?. |
| Include Attachments | includeAttachments |  | boolean | If set to true, attachments content will also be retrieved along with the email. |
| Search Query | searchQuery |  | string | Search query (like in the Outlook client) to filter emails. |
| Top | top |  | integer | Number of emails to retrieve (default: 10). |

Retorna: Represents a wrapper object for batch response Body BatchResponse[ClientReceiveMessage]

## Get emails (V3)

This operation gets emails from a folder via graph apis. Please note that filtering related to these fields: To, Cc, To Or Cc, From, Importance, Fetch Only With Attachments, Subject Filter, is performed using first 250 emails in a given mail folder. To avoid that limitation you can use 'Search Query' field and search the entire folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder | folderPath |  | string | Mail folder to retrieve emails from (default: 'Inbox'). |
| To | to |  | email | Recipient email addresses separated by semicolons (If any match, the trigger will run). |
| CC | cc |  | email | CC recipient email addresses separated by semicolons (If any match, the trigger will run). |
| To or CC | toOrCc |  | email | To or CC recipient email addresses separated by semicolons (If any match, the trigger will run). |
| From | from |  | email | Sender email addresses separated by semicolons (If any match, the trigger will run). |
| Importance | importance |  | string | Importance of the email (Any, High, Normal, Low). |
| Only with Attachments | fetchOnlyWithAttachment |  | boolean | If set to true, only emails with an attachment will be retrieved. Emails without any attachments will be skipped. If set to false, all emails will be retrieved. |
| Subject Filter | subjectFilter |  | string | String to look for in the subject line. |
| Fetch Only Unread Messages | fetchOnlyUnread |  | boolean | Retrieve only unread emails?. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to retrieve mails from. |
| Include Attachments | includeAttachments |  | boolean | If set to true, attachments content will also be retrieved along with the email. |
| Search Query | searchQuery |  | string | Search query to filter emails. How to use '$search' parameter please refer to: https://docs.microsoft.com/graph/query-parameters#search-parameter. |
| Top | top |  | integer | Number of emails to retrieve (default: 10, max: 1000). |

Retorna: Represents a wrapper object for batch response Body BatchResponse[GraphClientReceiveMessage]

## Get emails [DEPRECATED]

This action has been deprecated. Please use Get emails (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder | folderPath |  | string | Mail folder to retrieve emails from (default: 'Inbox'). |
| Fetch Only Unread Messages | fetchOnlyUnread |  | boolean | Retrieve only unread emails?. |
| Include Attachments | includeAttachments |  | boolean | If set to true, attachments content will also be retrieved along with the email. |
| Search Query | searchQuery |  | string | Search query (like in the Outlook client) to filter emails. |
| Top | top |  | integer | Number of emails to retrieve (default: 10). |

Retorna: response array of ClientReceiveMessageStringEnums

## Get event (V1) [DEPRECATED]

This action has been deprecated. Please use Get event (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Item id | id | True | string | Select an event |

Retorna: Connector specific calendar event model class for the backend Body CalendarEventBackend

## Get event (V2) [DEPRECATED]

This action has been deprecated. Please use Get event (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Item id | id | True | string | Select an event |

Retorna: Connector specific calendar event model class for the client Body CalendarEventClientReceiveStringEnums

## Get event (V3)

This operation gets a specific event from a calendar using Graph API. (V3)

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Item id | id | True | string | Select an event |

Retorna: Connector specific calendar event model class for the client with Graph API Body GraphCalendarEventClientReceive

## Get events (V1) [DEPRECATED]

This action has been deprecated. Please use Get events (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: Entity list response Body EntityListResponse[CalendarEventBackend]

## Get events (V2) [DEPRECATED]

This action has been deprecated. Please use Get events (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: Entity list response Body EntityListResponse[CalendarEventClientReceiveStringEnums]

## Get events (V3) [DEPRECATED]

This action has been deprecated. Please use Get events (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: The list of calendar items Body CalendarEventListClientReceive

## Get events (V4)

This operation gets events from a calendar using Graph API. (V4)

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |

Retorna: The list of calendar items returned by Graph API Body GraphCalendarEventListClientReceive

## Get mail tips for a mailbox (V2)

Get mail tips for a mailbox such as automatic replies / OOF message or if the mailbox is full. This is not available in GccHigh and Mooncake.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Email Addresses | EmailAddresses | True | array of string | Address of the mailbox to get mail tips for. |

Retorna: `value` (array of MailTipsClientReceiv…)

## Get mail tips for a mailbox [DEPRECATED]

This action has been deprecated. Please use Get mail tips for a mailbox (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Original Mailbox Address | mailboxAddress | True | string | Address of the mailbox to get mail tips for. |

Retorna: Mail tips client model returned to the caller Body MailTipsClientReceive

## Get Outlook category names

This operation gets Outlook category display names.

Retorna: response array of GraphOutlookCategory

## Get room lists (V2)

Get all the room lists defined in the user's tenant

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Get room lists [DEPRECATED]

This action has been deprecated. Please use Get room lists (V2) instead.

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Get rooms (V2)

Get all the meeting rooms defined in the user's tenant

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Get rooms [DEPRECATED]

This action has been deprecated. Please use Get rooms (V2) instead.

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Get rooms in room list (V2)

Get the meeting rooms in a specific room list

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Room list | room_list | True | string | Room list to find rooms in |

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Get rooms in room list [DEPRECATED]

This action has been deprecated. Please use Get rooms in room list (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Room list | room_list | True | string | Room list to find rooms in |

Retorna: `value` (array of object), `Name` (string), `Address` (string)

## Mark as read [DEPRECATED]

This action has been deprecated. Please use Mark as read or unread (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be marked as read. |

## Mark as read or unread (V2) [DEPRECATED]

This action has been deprecated. Please use Mark as read or unread (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be marked. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to update mail. |
| Mark as | isRead |  | boolean | Mark as read/unread. |

## Mark as read or unread (V3)

This operation marks an email as read/unread.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be marked. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to update mail. |
| Mark as | isRead | True | boolean | Mark as read/unread. |

## Move email (V2)

This operation moves an email to the specified folder within the same mailbox.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be moved. |
| Folder | folderPath | True | string | Mail folder to move the email to. |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to move mail from. |

Retorna: Graph Client Receive Email Message Body GraphClientReceiveMessage

## Move email [DEPRECATED]

This action has been deprecated. Please use Move email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to be moved. |
| Folder | folderPath | True | string | Mail folder to move the email to. |

Retorna: Receive Email Message Body ClientReceiveMessageStringEnums

## Reply to email (V2) [DEPRECATED]

This action has been deprecated. Please use Reply to email (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to reply to. |
| To | To |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| CC | Cc |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| BCC | Bcc |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| Subject | Subject |  | string | Email subject (if empty, the original subject used). |
| Body | Body |  | string | Content of the email. |
| Reply All | ReplyAll |  | boolean | True to reply to all recipients. (default: False) |
| Is HTML | IsHtml |  | boolean | True to send the reply as HTML. (default: True) |
| Importance | Importance |  | string | Pick an importance. (default: Low) |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to reply from. |

## Reply to email (V3)

This operation replies to an email.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to reply to. |
| To | To |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| CC | Cc |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| BCC | Bcc |  | email | Example: recipient1@domain.com; recipient2@domain.com |
| Subject | Subject |  | string | Email subject (if empty, the original subject used). |
| Body | Body |  | html | Content of the email. |
| Reply All | ReplyAll |  | boolean | True to reply to all recipients. (default: False) |
| Importance | Importance |  | string | Pick an importance. (default: Low) |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Original Mailbox Address | mailboxAddress |  | string | Address of the shared mailbox to reply from. |
| Extract Sensitivity Label | extractSensitivityLabel |  | string | Select if you want to extract Sensitivity label ( "false", "true"). |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | string | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

## Reply to email [DEPRECATED]

This action has been deprecated. Please use Reply to email (V3) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Id of the email to reply to. |
| Comment | comment | True | string | Reply comment. |
| Reply All | replyAll |  | boolean | Reply to all recipients. |

## Respond to an event invite (V2)

Respond to an event invite.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Event Id | event_id | True | string | Id of the event to respond to. |
| Response | response | True | string | Response for the event invite |
| Comment | Comment |  | string | Comment |
| Send response? | SendResponse |  | boolean | Send response to organizer? |

## Respond to an event invite [DEPRECATED]

This action has been deprecated. Please use Respond to an event invite (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Event Id | event_id | True | string | Id of the event to respond to. |
| Response | response | True | string | Response for the event invite |
| Comment | Comment |  | string | Comment |
| Send response? | SendResponse |  | boolean | Send response to organizer? |

## Send a Draft message

This operation sends a Draft message.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message Id | messageId | True | string | Message Id. |

## Send an email (V2)

This operation sends an email message.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | html | Specify the body of the mail |
| From (Send as) | From |  | email | Email address to send mail from (requires "Send as" or "Send on behalf of" permission for that mailbox). For more info on granting permissions please refer https://docs.microsoft.com/office365/admin/… |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |

## Send an email [DEPRECATED]

This action has been deprecated. Please use Send an email (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| From (Send as) | From |  | email | Email address to send mail from (requires "Send as" or "Send on behalf of" permission for that mailbox). For more info on granting permissions please refer https://docs.microsoft.com/office365/admin/… |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | string | Specify the body of the mail |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |
| Is HTML | IsHtml |  | boolean | Is Html? |

## Send an email from a shared mailbox (V2)

This operation sends an email from a shared mailbox. Your account should have permission to access the mailbox for this operation to succeed.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Original Mailbox Address | MailboxAddress | True | email | Specify email address of a shared mailbox like someone@contoso.com |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | html | Specify the body of the mail |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |

## Send an email from a shared mailbox [DEPRECATED]

This action has been deprecated. Please use Send an email from a shared mailbox (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Original Mailbox Address | MailboxAddress | True | email | Specify email address of a shared mailbox like someone@contoso.com |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | string | Specify the body of the mail |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |
| Is HTML | IsHtml |  | boolean | Is Html? |

## Send an HTTP request

Construct a Microsoft Graph REST API request to invoke. These segments are supported: 1st segement: /me, /users/<userId> 2nd segment: messages, mailFolders, events, calendar, calendars, outlook, inferenceClassification. Learn more: https://docs.microsoft.com/en-us/graph/use-the-api.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| URI | Uri | True | string | The full or relative URI. Example: https://graph.microsoft.com/{version}/{resource}. |
| Method | Method | True | string | The HTTP method (default is GET). |
| Body | Body |  | binary | The request body content. |
| Content-Type | ContentType |  | string | The content-type header for the body (default is application/json). |
| CustomHeader1 | CustomHeader1 |  | string | Custom header 1. Specify in format: header-name: header-value |
| CustomHeader2 | CustomHeader2 |  | string | Custom header 2. Specify in format: header-name: header-value |
| CustomHeader3 | CustomHeader3 |  | string | Custom header 3. Specify in format: header-name: header-value |
| CustomHeader4 | CustomHeader4 |  | string | Custom header 4. Specify in format: header-name: header-value |
| CustomHeader5 | CustomHeader5 |  | string | Custom header 5. Specify in format: header-name: header-value |

Retorna: response ObjectWithoutType

## Send approval email

This operation sends an approval email and waits for a response from the recipient. Please refer to the following link regarding the support of actionable messages in different mail clients: https://docs.microsoft.com/outlook/actionable-messages/#outlook-version-requirements-for-actionable-messages.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject |  | string | Subject |
| User Options | Options |  | string | User Options |
| Header Text | HeaderText |  | string | Header text for email body |
| Selection Text | SelectionText |  | string | Header text for users options selection |
| Body | Body |  | string | Body |
| Importance | Importance |  | string | Importance |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Use only HTML message | UseOnlyHTMLMessage |  | boolean | Use only HTML message |
| Hide HTML message | HideHTMLMessage |  | boolean | If set to Yes, then the email body is hidden and only message card is displayed. Email clients which do not support actionable messages will display HTML message regardless of the parameter value. |
| Show HTML confirmation dialog | ShowHTMLConfirmationDialog |  | boolean | If set to Yes then a dialog wil be shown to confirm selected option of HTML message |

Retorna: Approval Email Response Body ApprovalEmailResponse

## Send email with options

This operation sends an email with multiple options and waits for the recipient to respond back with one of the options. Please refer to the following link regarding the support of actionable messages in different mail clients: https://docs.microsoft.com/outlook/actionable-messages/#outlook-version-requirements-for-actionable-messages.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject |  | string | Subject of the email |
| User Options | Options |  | string | List of comma separated options for the email response |
| Header Text | HeaderText |  | string | Header text for email body |
| Selection Text | SelectionText |  | string | Header text for users options selection |
| Body | Body |  | string | Body of the email |
| Importance | Importance |  | string | Importance |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Use only HTML message | UseOnlyHTMLMessage |  | boolean | Use only HTML message |
| Hide HTML message | HideHTMLMessage |  | boolean | If set to Yes, then the email body is hidden and only message card is displayed. Email clients which do not support actionable messages will display HTML message regardless of the parameter value. |
| Show HTML confirmation dialog | ShowHTMLConfirmationDialog |  | boolean | If set to Yes then a dialog wil be shown to confirm selected option of HTML message |
| Hide Microsoft footer | HideMicrosoftFooter |  | boolean | If set to Yes, then the Microsoft footer is hidden in the email body. |

Retorna: Approval Email Response Body ApprovalEmailResponse

## Set up automatic replies (V2)

Set the automatic replies setting for your mailbox.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Status | status | True | string | Automatic reply setting status |
| External Audience | externalAudience | True | string | The audience that will see the external reply message |
| DateTime | dateTime |  | string | Scheduled start time (example: '2017-08-29T04:00:00.0000000') |
| TimeZone | timeZone |  | string | TimeZone (example: 'Pacific Standard Time') |
| DateTime | dateTime |  | string | Scheduled end time (example: '2017-08-29T05:00:00.0000000') |
| TimeZone | timeZone |  | string | TimeZone (example: 'Pacific Standard Time') |
| Internal Reply Message | internalReplyMessage |  | string | Message for people within your organization |
| External Reply Message | externalReplyMessage |  | string | Message for people outside your organization |

Retorna: `automaticRepliesSetting` (AutomaticRepliesSettingClient…)

## Set up automatic replies [DEPRECATED]

This action has been deprecated. Please use Set up automatic replies (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Status | Status | True | string | Automatic reply setting status |
| External Audience | ExternalAudience | True | string | The audience that will see the external reply message |
| Start Time | ScheduledStartDateTimeOffset |  | string | Scheduled start time (example: '2016-11-01T15:30:00-00:00Z') |
| End Time | ScheduledEndDateTimeOffset |  | string | Scheduled end time (example: '2016-11-01T15:30:00-00:00Z') |
| Internal Reply Message | InternalReplyMessage |  | string | Message for people within your organization |
| External Reply Message | ExternalReplyMessage |  | string | Message for people outside your organization |

## Update contact (V2)

This operation updates a contact in a contacts folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Select a contacts folder |
| Id | id | True | string | Unique identifier of contact to update |
| Id | id |  | string | The contact's unique identifier. |
| Parent folder id | parentFolderId |  | string | The ID of the contact's parent folder |
| Birthday | birthday |  | date-time | The contact's birthday |
| File as | fileAs |  | string | The name the contact is filed under |
| Display Name | displayName |  | string | The contact's display name |
| Given name | givenName | True | string | The contact's given name |
| Initials | initials |  | string | The contact's initials |
| Middle name | middleName |  | string | The contact's middle name |
| Nickname | nickName |  | string | The contact's nickname |
| Surname | surname |  | string | The contact's surname |
| Title | title |  | string | The contact's title |
| Generation | generation |  | string | The contact's generation |
| name | name |  | string |  |
| address | address |  | email |  |
| IM addresses | imAddresses |  | array of string | The contact's instant messaging (IM) addresses |
| JobTitle | jobTitle |  | string | The contact's job title |
| Company name | companyName |  | string | The name of the contact's company |
| Department | department |  | string | The contact's department |
| Office location | officeLocation |  | string | The location of the contact's office |
| Profession | profession |  | string | The contact's profession |
| Business home page | businessHomePage |  | string | The business home page of the contact |
| Assistant name | assistantName |  | string | The name of the contact's assistant |
| Manager | manager |  | string | The name of the contact's manager |
| Home phones | homePhones | True | array of string | The contact's home phone numbers |
| Business phones | businessPhones |  | array of string | The contact's business phone numbers |
| Mobile phone | mobilePhone |  | string | The contact's mobile phone number |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Street | street |  | string | The contact's street address. |
| City | city |  | string | The contact's city. |
| State | state |  | string | The contact's state. |
| Country Or Region | countryOrRegion |  | string | The contact's country of region. |
| Postal code | postalCode |  | string | The contact's postal code. |
| Yomi company name | yomiCompanyName |  | string | The phonetic Japanese company name of the contact |
| Yomi given name | yomiGivenName |  | string | The phonetic Japanese given name (first name) of the contact |
| Yomi surname | yomiSurname |  | string | The phonetic Japanese surname (last name) of the contact |
| Categories | categories |  | array of string | The categories associated with the contact |
| Change key | changeKey |  | string | Identifies the version of the event object |
| Created time | createdDateTime |  | date-time | The time the contact was created |
| Last modified time | lastModifiedDateTime |  | date-time | The time the contact was modified |

Retorna: Contact Body ContactResponse_V2

## Update contact [DEPRECATED]

This action has been deprecated. Please use Update contact (V2) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | table | True | string | Select a contacts folder |
| Id | id | True | string | Unique identifier of contact to update |
| Id | Id |  | string | The contact's unique identifier. |
| Parent folder id | ParentFolderId |  | string | The ID of the contact's parent folder |
| Birthday | Birthday |  | date-time | The contact's birthday |
| File as | FileAs |  | string | The name the contact is filed under |
| Display Name | DisplayName |  | string | The contact's display name |
| Given name | GivenName | True | string | The contact's given name |
| Initials | Initials |  | string | The contact's initials |
| Middle name | MiddleName |  | string | The contact's middle name |
| Nickname | NickName |  | string | The contact's nickname |
| Surname | Surname |  | string | The contact's surname |
| Title | Title |  | string | The contact's title |
| Generation | Generation |  | string | The contact's generation |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| IM addresses | ImAddresses |  | array of string | The contact's instant messaging (IM) addresses |
| JobTitle | JobTitle |  | string | The contact's job title |
| Company name | CompanyName |  | string | The name of the contact's company |
| Department | Department |  | string | The contact's department |
| Office location | OfficeLocation |  | string | The location of the contact's office |
| Profession | Profession |  | string | The contact's profession |
| Business home page | BusinessHomePage |  | string | The business home page of the contact |
| Assistant name | AssistantName |  | string | The name of the contact's assistant |
| Manager | Manager |  | string | The name of the contact's manager |
| Home phones | HomePhones | True | array of string | The contact's home phone numbers |
| Business phones | BusinessPhones |  | array of string | The contact's business phone numbers |
| Mobile phone | MobilePhone1 |  | string | The contact's mobile phone number |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Yomi company name | YomiCompanyName |  | string | The phonetic Japanese company name of the contact |
| Yomi given name | YomiGivenName |  | string | The phonetic Japanese given name (first name) of the contact |
| Yomi surname | YomiSurname |  | string | The phonetic Japanese surname (last name) of the contact |
| Categories | Categories |  | array of string | The categories associated with the contact |
| Change key | ChangeKey |  | string | Identifies the version of the event object |
| Created time | DateTimeCreated |  | date-time | The time the contact was created |
| Last modified time | DateTimeLastModified |  | date-time | The time the contact was modified |

Retorna: Contact response Body ContactResponse

## Update event (V1) [DEPRECATED]

This action has been deprecated. Please use Update event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | id | True | string | Select an event |
| Id | Id |  | string | The Event's unique identifier |
| Response | Response |  | string |  |
| Time | Time |  | date-time |  |
| Type | Type |  | string |  |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| ContentType | ContentType |  | string |  |
| Content | Content |  | string |  |
| Body preview | BodyPreview |  | string | The preview of the message associated with the event |
| Categories | Categories |  | array of string | The categories associated with the event |
| Change key | ChangeKey |  | string | This property identifies the version of the event object. Every time the event is changed, ChangeKey changes as well. |
| Created time | DateTimeCreated |  | date-time | The date and time that the event was created |
| Last modified time | DateTimeLastModified |  | date-time | The date and time that the event was last modified |
| End time | End | True | date-time | The end time of the event |
| End time zone | EndTimeZone |  | string | This property specifies the time zone of the meeting end time. The value must be as defined in Windows (example: 'Pacific Standard Time'). |
| Has attachments? | HasAttachments |  | boolean | Set to true if the event has attachments |
| Event Unique ID | ICalUId |  | string | A unique identifier that is shared by all instances of an event across different calendars |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Is cancelled? | IsCancelled |  | boolean | Set to true if the event has been canceled |
| Is Organizer | IsOrganizer |  | boolean | Set to true if the message sender is also the organizer |
| DisplayName | DisplayName |  | string |  |
| Street | Street |  | string |  |
| City | City |  | string |  |
| State | State |  | string |  |
| CountryOrRegion | CountryOrRegion |  | string |  |
| PostalCode | PostalCode |  | string |  |
| Altitude | Altitude |  | double |  |
| Latitude | Latitude |  | double |  |
| Longitude | Longitude |  | double |  |
| Accuracy | Accuracy |  | double |  |
| AltitudeAccuracy | AltitudeAccuracy |  | double |  |
| Name | Name |  | string |  |
| Address | Address |  | email |  |
| Type | Type |  | string |  |
| Interval | Interval |  | integer |  |
| Month | Month |  | integer |  |
| DayOfMonth | DayOfMonth |  | integer |  |
| DaysOfWeek | DaysOfWeek |  | array of string |  |
| FirstDayOfWeek | FirstDayOfWeek |  | string |  |
| Index | Index |  | string |  |
| Type | Type |  | string |  |
| StartDate | StartDate |  | date-time |  |
| EndDate | EndDate |  | date-time |  |
| NumberOfOccurrences | NumberOfOccurrences |  | integer |  |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |
| Response | Response |  | string |  |
| Time | Time |  | date-time |  |
| Series master id | SeriesMasterId |  | string | Unique identifier for Series Master event type |
| Show as | ShowAs |  | string | Shows as free or busy |
| Start time | Start | True | date-time | The start time of the event |
| Start time zone | StartTimeZone |  | string | This property specifies the time zone of the meeting start time. The value must be as defined in Windows (example: 'Pacific Standard Time'). |
| Subject | Subject | True | string | Event subject |
| Type | Type |  | string | The event type: Single Instance, Occurrence, Exception, or Series Master |
| Web link | WebLink |  | uri | The preview of the message associated with the event |
| Reason | Reason |  | string | The reason property used by O365 sync events protocol, will be 'deleted' if its a deleted event. |

Retorna: Connector specific calendar event model class for the backend Body CalendarEventBackend

## Update event (V2) [DEPRECATED]

This action has been deprecated. Please use Update event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | id | True | string | Select an event |
| Subject | Subject | True | string | Event subject |
| Start time | Start | True | date-time | Start time of the event (example: '2016-11-01T14:30:00Z') |
| End time | End | True | date-time | End time of the event (example: '2016-11-01T15:30:00Z') |
| Time zone | TimeZone |  | string | Time zone of the event |
| Required attendees | RequiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | OptionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | Body |  | string | Body of the message associated with the event |
| Is HTML | IsHtml |  | boolean | Set to true if the body is Html |
| Location | Location |  | string | Location of the event |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | Recurrence |  | string | The recurrence pattern for the event |
| Recurrence end time | RecurrenceEnd |  | date-time | End time of the recurrence |
| Number of occurrences | NumberOfOccurrences |  | integer | How many times to repeat the event |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Show as | ShowAs |  | string | Status to show during the event |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |

Retorna: Connector specific calendar event model class for the client Body CalendarEventClientReceiveStringEnums

## Update event (V3) [DEPRECATED]

This action has been deprecated. Please use Update event (V4) instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | id | True | string | Select an event |
| Subject | Subject | True | string | Event subject |
| Start time | Start | True | date-time | Start time of the event (example: '2016-11-01T14:30:00Z') |
| End time | End | True | date-time | End time of the event (example: '2016-11-01T15:30:00Z') |
| Time zone | TimeZone |  | string | Time zone of the event |
| Required attendees | RequiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | OptionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | ResourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | Body |  | html | Body of the message associated with the event |
| Location | Location |  | string | Location of the event |
| Importance | Importance |  | string | The importance of the event: Low, Normal, or High |
| Is all day event? | IsAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | Recurrence |  | string | The recurrence pattern for the event |
| Recurrence end time | RecurrenceEnd |  | date-time | End time of the recurrence |
| Number of occurrences | NumberOfOccurrences |  | integer | How many times to repeat the event |
| Reminder | Reminder |  | integer | Time in minutes before event start to remind |
| Show as | ShowAs |  | string | Status to show during the event |
| Response requested | ResponseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |

Retorna: Connector specific calendar event model class for the client Body CalendarEventClientReceiveStringEnums

## Update event (V4)

This operation updates an event in a calendar using Graph API.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | table | True | string | Select a calendar |
| Id | id | True | string | Select an event |
| Subject | subject | True | string | Event subject |
| Start time | start | True | date-no-tz | Start time of the event (example: '2017-08-29T04:00:00') |
| End time | end | True | date-no-tz | End time of the event (example: '2017-08-29T05:00:00') |
| Time zone | timeZone | True | string | Time zone of the event |
| Required attendees | requiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | optionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| Resource attendees | resourceAttendees |  | string | Resource attendees for the event separated by semicolons |
| Body | body |  | html | Body of the message associated with the event |
| Categories | categories |  | array of string | The categories associated with the event |
| Location | location |  | string | Location of the event |
| Importance | importance |  | string | The importance of the event: low, normal, or high |
| Is all day event? | isAllDay |  | boolean | Set to true if the event lasts all day |
| Recurrence | recurrence |  | string | The recurrence pattern for the event: none, daily, weekly, monthly or yearly |
| Selected days of week | selectedDaysOfWeek |  | array of string | Days of week for weekly recurrence |
| Recurrence end date | recurrenceEnd |  | date | End Date of the recurrence |
| Number of occurrences | numberOfOccurences |  | integer | How many times to repeat the event |
| Reminder | reminderMinutesBeforeStart |  | integer | Time in minutes before event start to remind |
| Is reminder on | isReminderOn |  | boolean | Set to true if an alert is set to remind the user of the event. |
| Show as | showAs |  | string | Status to show during the event: free, tentative, busy, oof, workingElsewhere or unknown |
| Response requested | responseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted or declined |
| Sensitivity | sensitivity |  | string | The possible values are: normal, personal, private, confidential |

Retorna: Connector specific calendar event model class for the client with Graph API Body GraphCalendarEventClientReceive

## Update my contact's photo

Updates the photo of the specified contact of the current user. The size of the photo must be less than 4 MB.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder id | folder | True | string | Select a contacts folder |
| Item id | id | True | string | Unique identifier of a contact to update photo |
| Image content | body | True | binary | Image content |

## Updates an email Draft message

This operation updates an an email Draft message.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| To | To | True | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Subject | Subject | True | string | Specify the subject of the mail |
| Body | Body | True | html | Specify the body of the mail |
| From (Send as) | From |  | email | Email address to send mail from (requires "Send as" or "Send on behalf of" permission for that mailbox). For more info on granting permissions please refer https://docs.microsoft.com/office365/admin/… |
| CC | Cc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| BCC | Bcc |  | email | Specify email addresses separated by semicolons like someone@contoso.com |
| Name | Name | True | string | Attachment name |
| Content | ContentBytes | True | byte | Attachment content |
| Sensitivity | Sensitivity |  | string | Sensitivity |
| Reply To | ReplyTo |  | email | The email addresses to use when replying |
| Importance | Importance |  | string | Importance |
| Message Id | messageId | True | string | Message Id. |
