# My Birthday party initial invited guest. 
invited_guests = ['maurice','hosea','jing','innocent']
for guest in invited_guests:
    print(f"\n Hello {guest.title()},I would like to invite you to my party.")

# Maurice gave an excuse, hence i had to send an appology to the rest of my guests. 
invited_guests.remove('maurice')
for guest in invited_guests:
    print(f"\nDear {guest.title()}, Am sorry to announce that Maurice is not going to be present.\n Please find the new invited guest list below.")
    print(invited_guests)

    # A note to Maurice. 
print(f"\nDear Maurice, Am Wishing you a safe journey to Spain, i hope next years birthday party you're going to be available.")

# A bigger dinner table has been found, i need to add 3 more guests. 
invited_guests.insert(0,'amina')
invited_guests.insert(2, 'mphumi') 
invited_guests.append('rose')
print(invited_guests)

# Here is a new invitation message to all my guests 
for guest in invited_guests:
    print(f"\nHello {guest.title()}, I would like to invite you to my party.")

#opps unforseen circumstance!
print(f" \nWith a broken heart am sorry to let you know that the space i planned for is no longer available,\n hence the alternative space will only accomodate 2 people.")

# An appology message
print(f"\nDear {invited_guests.pop(0).title()},Am sorry for such an inconviniance.")
print(f"\nDear {invited_guests.pop(1).title()},Am sorry for such an inconviniance.")
print(f"\nDear {invited_guests.pop(3).title()},Am sorry for such an inconviniance.")
print(f"\nDear {invited_guests.pop(1).title()},Am sorry for such an inconviniance.")
print(invited_guests)

#now the work is done
invited_guests.remove('hosea')
invited_guests.remove('innocent')
print(invited_guests)