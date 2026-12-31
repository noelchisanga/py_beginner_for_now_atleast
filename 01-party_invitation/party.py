# My Birthday party initial invited guest. 
invited_guests = ['maurice','hosea','jing','innocent']
print(f" Hello {invited_guests[0].title()},I would like to invite you to my party.")
print(f" Hello {invited_guests[1].title()},I would like to invite you to my party.")
print(f" Hello {invited_guests[2].title()},I would like to invite you to my party.")
print(f" Hello {invited_guests[3].title()},I would like to invite you to my party.")

# Maurice gave an excuse, hence i had to send an appology to the rest of my guests. 
print(f"\nDear {invited_guests[1].title()}, Am sorry to announce that {invited_guests[0].title()} is not going to be present.\n Please find the new invited guest list below.")
print(f"Dear {invited_guests[2].title()}, Am sorry to announce that {invited_guests[0].title()} is not going to be present.\n Please find the new invited guest list below.")
print(f"Dear {invited_guests[3].title()}, Am sorry to announce that {invited_guests[0].title()} is not going to be present.\n Please find the new invited guest list below.")

# A note to Maurice and my remainging guests respectively. 
print(f"\nDear {invited_guests.pop(0)},Am Wishing you a safe journey to Spain, i hope next years birthday party you're going to be available.")
print(f" The remaining guests includes, {invited_guests}")

# A bigger dinner table has been found, i need to add 3 more guests. 
invited_guests.insert(0,'amina')
invited_guests.insert(2, 'mphumi') 
invited_guests.append('rose') #remember to put ''
print(invited_guests)

# Here is a new invitation message to all my guests 
print(f"\nHello {invited_guests[0].upper()}, I would like to invite you to my party.")
print(f"Hello {invited_guests[1].upper()}, I would like to invite you to my party.")
print(f"Hello {invited_guests[2].upper()}, I would like to invite you to my party.")
print(f"Hello {invited_guests[3].upper()}, I would like to invite you to my party.")
print(f"Hello {invited_guests[4].upper()}, I would like to invite you to my party.")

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