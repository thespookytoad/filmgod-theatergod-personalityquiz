def quiz_start():
  film_god = 0
  theater_god = 0
  number = 0

  questions = [
      "What's your ideal night out?",
      "Pick a color!",
      "Do you prefer science and math or history and english?",
      "Pick a book I read recently.",
      "Do you prefer watching movies or television shows?",
      "Do you read more physical books or e-books?",
      "Are you more of a type A person or a type B person?",
      "Stage crew or lead actor?",
      "Pick a film I watched recently.",
      "Choose an aspect of UX/UI design.",
      "Summer or winter?",
      "Pick a stage show I watched recently.",
      "Now pick a musical I was on stage crew for.",
      "Finally... which one do you want to get?"]
  options = [
      "a. going to a double feature at the local cinema\nb. seeing the latest broadway musical",
      "a. red\nb. blue",
      "a. science and math\nb. history and english",
      "a. bury your gays by chuck tingle\nb. the oracle of maracoor by gregory maguire",
      "a. movies\nb. tv shows",
      "a. e-books\nb. physical books",
      "a. type A\nb. type B",
      "a. stage crew\nb. lead actor",
      "a. primetime (2026)\nb. rent (2005)",
      "a. coding\nb. visual design",
      "a. winter\nb. summer",
      "a. little shop of horrors\nb. hadestown",
      "a. the guy who didn't like musicals\nb. shrek the musical",
      "a. theater god\nb. film god"]

  print("Are you more like Film God or Theater God?")
  print("For each response, type 'a' or 'b'.")
  print("\n")

  for n in questions:
    print(f"Question {number}: {questions[number]}")
    print(f"{options[number]}")
    answer = input("Answer: ")
    if answer == 'a':
      film_god += 1
    elif answer == 'b':
      theater_god += 1
    print("\n")
    number += 1

  if film_god > theater_god:
    winner = "Film God"
    text = "You love movies and you hate musicals. Also you're pretentious about everything."
  elif film_god < theater_god:
    winner = "Theater God"
    text = "You're probably very dramatic. That's all I have to say."
  else:
    winner = "both of them equally"
    text = "You're a bit of Josh and a bit of Bill. Good job."

  print(f"You are like {winner}! {text}")
