@@@ lukasz-gadek
hook: Zdrofit+ redesign (Nov 2026), title-based
proof: two photos, 80+ body measurements, 100+ clients (proof-points.md)
--- M1
Hi Łukasz,

The redesigned Zdrofit+ app brings simpler access to workouts and the calendar. That makes it a good time to ask how body progress could be measured between club visits.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan inside the app. Two photos from the member's phone return 80+ body measurements and body composition estimates.

Each scan comes back to Benefit Systems as one timestamped record through the API, under the Zdrofit brand, with no hardware in the clubs.

As CEO of the fitness branch, where in the Zdrofit+ journey would a measured body record fit best?

Olena
--- M2
Hi Łukasz,

A first progress check after joining is one place the record could sit. Members would see their own 80+ body measurements, and Benefit Systems would choose what each person sees. 3DLOOK has worked with 100+ clients.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

I can show how it would look inside Zdrofit+ on a short call.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ katarzyna-puchalska-77ba6366
hook: Zdrofit+ redesign (Nov 2026), IT delivery owner
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Katarzyna,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. A new step in that flow has to fit the app's structure first.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK for that step. Two photos in the app return 80+ body measurements and body composition estimates.

Each scan goes back to Benefit Systems as one timestamped record through the API, under the Zdrofit brand.

How would a new SDK step enter the Zdrofit+ onboarding and workout flow on your side?

Olena
--- M2
Hi Katarzyna,

On the technical side, we recommend the SDK with the API. Pose validation runs in the SDK's capture layer, and the record goes to the member profile through the API.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. 3DLOOK provides a DPA with Standard Contractual Clauses, and each scan uses a randomly generated identifier. Documents go through legal@3dlook.me.

The setup is described at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ for your team. A short call would cover it. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ jolantarycerz
hook: Zdrofit 24h/7 clubs, group strategy and new business development
proof: two photos, 80+ body measurements
--- M1
Hi Jolanta,

Zdrofit runs 24h/7 clubs, where members train at the hours they choose. A body progress step for them has to work at any hour too.

A scale reading cannot show where the body changed, and a photo with no measurement cannot compare one month with the next. At 3DLOOK we built FitXpress to add a scan inside the Zdrofit+ app. Two photos from the member's phone return 80+ body measurements and body composition estimates, with no hardware in the clubs and no trainer slot.

When Benefit Systems looks at new services for the clubs, how do you judge what belongs inside the Zdrofit+ app?

Olena
--- M2
Hi Jolanta,

That judgment gets easier with something concrete to look at. The scan returns 80+ body measurements per member, taken at any hour, as one timestamped record that Benefit Systems owns.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

If a short call helps, I am happy to show it. Or you can point me to whoever owns the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ jwojcinski
hook: Zdrofit+ members share workouts, path from LUX MED and PZU to Group IT; data processor review question
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Jarek,

Zdrofit+ members can write their own workouts and share them in the app. Any new member data that enters such an app needs a careful review.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK for that. Two photos in the app return 80+ body measurements and body composition estimates, and one timestamped record per scan goes back through the API.

How does your team review a new data processor before it touches member data in Zdrofit+?

Olena
--- M2
Hi Jarek,

For that review, the documents come first. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. 3DLOOK provides a DPA with Standard Contractual Clauses.

Photos are deleted after processing or kept up to 30 days under the company's policy, with blurring and face obfuscation. Each scan uses a randomly generated identifier. Documents go through legal@3dlook.me.

I can explain the setup on a short call. Or you can point me to the owner of the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ katarzyna-głowacka-
hook: Zdrofit's Krakow finding on regular activity and feeling good
proof: two photos, 80+ body measurements, body composition
--- M1
Hi Katarzyna,

Zdrofit's own Krakow data points to regular activity and feeling good as what matters most to people starting out. A progress step built on measurements can follow that line.

A scale reading cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan inside the Zdrofit+ app. Two photos return 80+ body measurements and body composition estimates, with Zdrofit's brand on the result screens.

Where would a measured progress step sit in the product strategy for Zdrofit+?

Olena
--- M2
Hi Katarzyna,

A measured record is one view Zdrofit can choose to show, next to workouts and classes. FitXpress returns it as one timestamped record per scan through the API, owned by Benefit Systems.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

The use case is described at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call would cover the rest. Or you can point me to the Zdrofit+ owner.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ karol-smolag-2a873a117
hook: Zdrofit+ redesign as a story for members, corporate communications background
proof: two photos, 80+ body measurements, SDK and API
--- M1
Hi Karol,

The redesigned Zdrofit+ app arrived in November, with simpler access to workouts and the calendar. A new feature inside it needs a clear story for members.

A typed weight or an unmeasured photo cannot show where the body changed. FitXpress gives the story something concrete. Members take two photos on their phone and see 80+ body measurements and body composition estimates in the Zdrofit design.

At 3DLOOK we built it as an SDK and API, which return one timestamped record per scan to Benefit Systems.

How would you explain a new measurement step to Zdrofit members?

Olena
--- M2
Hi Karol,

A plain explanation starts with what the member sees: two photos, then 80+ body measurements in the Zdrofit design. Benefit Systems owns the record behind it.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

A short call would help to shape that message. Or you can point me to whoever owns the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ magdalena-siwek-730249119
hook: Zdrofit+ members write and plan their own workouts
proof: two photos, 80+ body measurements, API
--- M1
Hi Magdalena,

In the Zdrofit+ app, members write their own workouts and plan them in a calendar. A body measurement would add one more fact to that plan.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan to the same app. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan comes back to Benefit Systems as one timestamped record through the API.

Which part of the Zdrofit+ journey would you point a new feature to first?

Olena
--- M2
Hi Magdalena,

One record next to the member's own workout plan is the simplest way to start. The member sees their measurements, and the club sees the same record.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

The page at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ shows the idea, and a short call would go deeper. Or you can point me to the member-app owner.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ paweł-ciechomski
hook: new products focus, trainer packages in Zdrofit+
proof: two photos, 80+ body measurements
--- M1
Hi Paweł,

Zdrofit+ members can find a personal trainer and buy a package inside the app. A trainer reviewing body change between sessions needs a measurement to compare.

At 3DLOOK we built FitXpress to add one. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan comes back to Benefit Systems as one timestamped record through the API, which trainer and member can both see.

When you assess a new product for the Zdrofit clubs, which signals decide that it belongs in the app?

Olena
--- M2
Hi Paweł,

Two signals are easy to read for a new product like this: how many members scan a second time, and whether trainers use the record. Each scan gives one timestamped record, and the club chooses what trainer and member see.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

If a short call is useful, I can show it. Or you can point me to whoever owns the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ zefiryn-tora-479b897a
hook: Zdrofit+ club pass and QR flow, online store and POS rollout at NEONET
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Zefiryn,

Zdrofit+ allows members to buy a club pass and open the gates by QR code. A scan step in the same flow would be one more onboarding step to place.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK for that. Two photos return 80+ body measurements and body composition estimates, and one timestamped record per scan goes back through the API.

Where would an SDK step sit in the Zdrofit+ onboarding, before or after the first workout is chosen?

Olena
--- M2
Hi Zefiryn,

Either position works with the SDK and API setup we recommend. Pose validation runs in the SDK's capture layer, and each scan uses a randomly generated identifier.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. Photos are deleted after processing or kept up to 30 days under the company's policy.

More at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call can settle the details. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ anetabarańska
hook: Zdrofit's 24h/7 clubs, service delivery background at Roche
proof: two photos, 80+ body measurements
--- M1
Hi Aneta,

Zdrofit's 24h/7 clubs allow members to train at hours they choose. A scan for them needs no trainer slot.

A scale reading cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan with no hardware in the clubs. Two photos return 80+ body measurements and body composition estimates, in one timestamped record per scan.

How would a structured record per scan reach the member profile in your systems?

Olena
--- M2
Hi Aneta,

The record path is short: the app sends two photos, and the API returns the structured record.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. 3DLOOK provides a DPA, photos are deleted after processing or within 30 days under Benefit Systems' policy, and documents go through legal@3dlook.me.

A short call would show the flow end to end. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ radosław-wojtczuk-b845bab4
hook: Zdrofit+ release this month, IT solutions role
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Radosław,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. For IT solutions, a further step in the app means scoping it for the next release.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK that adds a scan. Two photos return 80+ body measurements and body composition estimates, and the API sends one timestamped record per scan to Benefit Systems.

How would your team scope an SDK step for a release like this one?

Olena
--- M2
Hi Radosław,

Scoping starts with the setup: the SDK in the app, the API for the record. Pose validation runs in the SDK's capture layer.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. There is no integration fee.

The use case page is https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and I can take your team through the technical side on a short call. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ zdzisław-sondej-862279b5
hook: Zdrofit+ redesign, enterprise architecture and cloud focus
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Zdzisław,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. For enterprise architecture, a new step in it raises the question of where the logic lives.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates. The SDK runs inside the app, and the API returns one timestamped record per scan to Benefit Systems.

Would you place such a step through the SDK in the app, or through the API from the backend?

Olena
--- M2
Hi Zdzisław,

We recommend both: the SDK in the app and the API for the record. Pose validation runs in the SDK's capture layer.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. 3DLOOK provides a DPA with Standard Contractual Clauses.

I can go through the architecture on a short call. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ michał-zawalich-381239b6
hook: sales and customer service direction, joining the Zdrofit+ app
proof: two photos, 80+ body measurements
--- M1
Hi Michał,

In the Zdrofit+ app, members buy a club pass and open the gates by QR code. The first weeks after joining are where progress starts, and a photo with no measurement cannot show it.

At 3DLOOK we built FitXpress to add a scan to that start. Two photos from the member's phone return 80+ body measurements and body composition estimates, under the Zdrofit brand. Each scan is one timestamped record for Benefit Systems.

Which moment after joining would you want the app to show a member their progress?

Olena
--- M2
Hi Michał,

A measured start gives that moment a clear first point. The member sees 80+ body measurements, and later scans show the change from it.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

There is an overview at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call would add detail. Or you can point me to whoever runs the app's onboarding.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ jakub-kloch-7b411293
hook: Zdrofit+ trainer packages, path from personal trainer to director
proof: two photos, 80+ body measurements, body composition
--- M1
Hi Jakub,

Zdrofit+ members can find a personal trainer and buy a package in the app. You started as a personal trainer yourself.

A scale reading cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan to the app. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan is one timestamped record through the API, which trainer and member can both see.

In your work with club teams, which body details do trainers ask for before planning a programme block?

Olena
--- M2
Hi Jakub,

A trainer's view of the record can stay simple: measurements first, then the change between scans. The club decides what the member sees.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

If you want to see it, a short call would do. Or you can point me to the head-office training lead.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ jarosław-czyż-9a8a0795
hook: 24h/7 Zdrofit clubs, sales leadership in fitness
proof: two photos, 80+ body measurements
--- M1
Hi Jarosław,

Zdrofit's 24h/7 clubs allow members to train at hours they choose. A progress step for them has to work at any hour.

A scale reading cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan inside Zdrofit+. Two photos from the member's phone return 80+ body measurements and body composition estimates. There is no hardware in the clubs, and Benefit Systems receives one timestamped record per scan through the API.

What do members need from the app to see their progress when they train at their own hours?

Olena
--- M2
Hi Jarosław,

A scan at home fits those hours. The member sees measurements in the Zdrofit design, whenever they train.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

The details are at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and I can cover them on a short call. Or you can point me to the member-app owner.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ tomasz-zareba-b69157109
hook: members who plan their own workouts in Zdrofit+
proof: two photos, 80+ body measurements, API
--- M1
Hi Tomasz,

Zdrofit+ members can write their own workouts and share them in the app. A body measurement would add one more fact next to those workouts.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan to the app. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan comes back to Benefit Systems as one timestamped record through the API.

Where would a progress step land for a member who plans their own workouts?

Olena
--- M2
Hi Tomasz,

The record can sit beside the member's plans, with the same Zdrofit design around it. Benefit Systems owns the record behind each scan.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

I can show it on a short call. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ karol-cender-491407136
hook: Zdrofit 24h/7 clubs, business projects
proof: two photos, 80+ body measurements
--- M1
Hi Karol,

In Zdrofit's 24h/7 clubs, members train at hours they choose, and a progress check should not depend on a trainer slot.

A scale reading cannot show where the body changed. At 3DLOOK we built FitXpress to add one scan inside Zdrofit+. Two photos return 80+ body measurements and body composition estimates. No hardware is needed in any club.

How do business projects decide which member services get a place in the app?

Olena
--- M2
Hi Karol,

For a business project, the question is what the member gets and what Benefit Systems receives. The member gets 80+ body measurements in the Zdrofit design, and Benefit Systems owns one timestamped record per scan.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

More at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call can cover the rest. Or you can point me to whoever owns the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ ann-bieńkowska
hook: Zdrofit+ members write their own workouts, product leadership background
proof: two photos, 80+ body measurements, body composition
--- M1
Hi Anna,

In the Zdrofit+ app, members write their own workouts and plan them in a calendar. A scan could add a measured starting point to each plan.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan comes back to Benefit Systems as one timestamped record through the API, under the Zdrofit brand.

In a product role like yours, what decides whether a new step belongs in a member app?

Olena
--- M2
Hi Anna,

A new step is easier to judge on a small group of members, against a comparable group on the usual flow. Benefit Systems sets the criteria before the start, and a wider rollout follows only if they are met.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

If a short call helps, I am glad to show it. Or you can point me to the Zdrofit+ owner.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ joanna-balcerzak-058b1711
hook: business product owner, Zdrofit+ redesign
proof: two photos, 80+ body measurements, body composition
--- M1
Hi Joanna,

The Zdrofit+ app was redesigned in November.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates, under the Zdrofit brand.

Where would a progress scan sit best in Zdrofit+: at joining, or after the first workouts?

Olena
--- M2
Hi Joanna,

At joining, the scan gives a measured start. After the first workouts, it gives a first comparison. FitXpress returns one timestamped record per scan through the API in both cases.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

There is an overview at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call could cover it. Or you can point me to the member-app owner.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ karolinawojtowicz
hook: Zdrofit+ redesign, product growth and go-to-market focus
proof: two photos, 80+ body measurements, API
--- M1
Hi Karolina,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. A new step in an app needs a measured effect.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan comes back to Benefit Systems as one timestamped record through the API, under the Zdrofit brand.

How do you check that a new step helps members finish onboarding in a club app?

Olena
--- M2
Hi Karolina,

One way is a small group of members who get the scan, against a comparable group on the usual flow. The count is onboarding completion in each group, with success criteria set before the start.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

I can talk it through on a short call. Or you can point me to whoever runs the app's onboarding.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ filipcybulski
hook: Zdrofit+ redesign, path from business systems analyst to product owner
proof: two photos, 80+ body measurements, API
--- M1
Hi Filip,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. Your path runs from business systems analyst to product owner at Benefit Systems.

A typed weight cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates. Each scan goes back through the API as one timestamped record.

How would a record with 80+ body measurements fit the member profile data you work with?

Olena
--- M2
Hi Filip,

The fields are structured, and each scan can be compared with the last one. Benefit Systems owns the record.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

The use case page is https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call could cover the data side. Or you can point me to whoever owns the digital roadmap.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
@@@ jaroslaw-zulpo
hook: Zdrofit+ redesign, delivery and product operations role
proof: SDK, API, two photos, 80+ body measurements
--- M1
Hi Jarek,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. Delivery for it means fitting each new step into a release plan.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK and API. Two photos in the app return 80+ body measurements and body composition estimates, and Benefit Systems receives one timestamped record per scan.

How is a new SDK step like this scheduled into delivery for the Zdrofit+ app?

Olena
--- M2
Hi Jarek,

The setup has two parts: the SDK in the app, and the API that carries the record to Benefit Systems.

FitXpress is not a medical device. It provides structured body data for coaching and program workflows.

If a short call helps, I can show the steps. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena
