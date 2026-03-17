import pygame, sys, ctypes, time, random

ctypes.windll.user32.SetProcessDPIAware()

pygame.init()

clock = pygame.time.Clock()


screen_width = 900
screen_height = 700

bg = (34, 139, 34)
grey = (220, 220, 220)
black = (0, 0, 0)
green = (0, 200, 0)
red = (255, 0, 0)
light_slot = (119, 136, 153)
dark_slot = (47, 79, 79)

screen = pygame.display.set_mode((screen_width, screen_height)) 
pygame.display.set_caption("BlackJack")


font = pygame.font.SysFont('Arial', 20)
textfont = pygame.font.SysFont('Comic Sans MS', 35)
game_end = pygame.font.SysFont('dejavusans', 100)
blackjack = pygame.font.SysFont('roboto', 70)

SUITS = ['c', 's', 'h', 'd']
RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

card_size = (72, 96)
card_center = (36, 48)
card_back_size = (72, 96)
card_back_center = (36, 48)


def text_objects(text, font):
    textsurface = font.render(text, True, black)
    return textsurface, textsurface.get_rect()

def end_text_objects(text, font, color):
    textsurface = font.render(text, True, color)
    return textsurface, textsurface.get_rect()

def game_texts(text, x, y):
    textsurf, textrect = text_objects(text, textfont)
    textrect.center = (x, y)
    screen.blit(textsurf, textrect)

    pygame.display.update() 

def game_finish(text, x, y, color):
    textsurf, textrect = end_text_objects(text, game_end, color)
    textrect.center = (x, y)
    screen.blit(textsurf, textrect)
    pygame.display.update()

def black_jack(text, x, y, color):
    textsurf, textrect = end_text_objects(text, blackjack, color)
    textrect.center = (x, y)
    screen.blit(textsurf, textrect)
    pygame.display.update()

def button(msg, x, y, w, h, ic, ac, action=None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x + w > mouse[0] > x and y + h > mouse[1] > y:               
        pygame.draw.rect(screen, ac, (x, y, w, h))
    else:
        pygame.draw.rect(screen, ic, (x, y, w, h))

    textsurf, textrect = text_objects(msg, font)
    textrect.center = ((x + (w/2)), (y + (h/2)))
    screen.blit(textsurf, textrect)     

class Deck():
    def __init__(self):
        self.cards = [(rank, suit) for rank in RANKS for suit in SUITS]
        self.build()

    def build(self):
        for values in RANKS:
            for suit in SUITS:
                self.cards.append((values, suit))

    def shuffle(self):  
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()

class Hand():
    def __init__(self):
        self.cards = []
        self.card_img = []
        self.value = 0

    def add_card(self, card):
        self.cards.append(card) 

    def calc_hand(self):

        self.value = 0

        first_card_index = [a_card[0] for a_card in self.cards]
        non_aces = [c for c in first_card_index if  c != 'A']
        aces = [c for c in first_card_index if  c == 'A']

        for card in non_aces:
            if card in ['J', 'Q', 'K']:
                self.value += 10
            else:
                self.value += int(card)

        for card in aces:
            if self.value <= 10:
                self.value += 11
            else:
                self.value += 1

    def display_cards(self):
        for card in self.cards:
            cards = "".join((card[0], card[1]))
            if cards not in self.card_img:
                self.card_img.append(cards) 

deck = Deck()
deck.shuffle()

class Play():
    def __init__(self):
        self.deck = Deck()
        self.dealer = Hand()
        self.player = Hand()
        self.deck.shuffle()

    def blackjack(self):
    
        show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()

        if self.player.value == 21 and self.dealer.value == 21:
            screen.blit(show_dealer_card, (550, 200))
            black_jack('Both With BlackJack', 500, 250, grey)
            time.sleep(4)
            self.play_or_exit()
        elif self.player.value == 21:
            screen.blit(show_dealer_card, (550, 200))
            black_jack('You Got BlackJack', 500, 250, grey)
            time.sleep(4)
            self.play_or_exit()                                             
        elif self.dealer.value == 21:
            screen.blit(show_dealer_card, (550, 200))
            black_jack('Dealer Has BlackJack', 500, 250, grey)
            time.sleep(4)
            self.play_or_exit() 

        self.player.value = 0
        self.dealer.value = 0   

    def deal(self):

        self.deck = Deck()
        self.deck.shuffle()

        self.dealer = Hand()
        self.player = Hand()

    
        for i in range(2):
            self.dealer.add_card(self.deck.deal())
            self.player.add_card(self.deck.deal())
        self.dealer.display_cards()
        self.player.display_cards()
        self.player_card = 1
        dealer_card = pygame.image.load('img/' + self.dealer.card_img[0] + '.png').convert()
        dealer_card_2 = pygame.image.load('img/dealer_back_card.png').convert()

        player_card = pygame.image.load('img/' + self.player.card_img[0] + '.png').convert()
        player_card_2 = pygame.image.load('img/' + self.player.card_img[1] + '.png').convert()


        game_texts('Dealers Hand Is:', 500, 150)

        screen.blit(dealer_card, (400, 200))
        screen.blit(dealer_card_2, (550, 200))


        game_texts('Your Hand Is:', 500, 400)

        screen.blit(player_card, (300, 450))
        screen.blit(player_card_2, (410, 450))
        self.blackjack()

    def hit(self):
        self.player.add_card(self.deck.deal())
        self.blackjack()
        self.player_card += 1

        if self.player_card == 2:
            self.player.calc_hand()
            self.player.display_cards()
            player_card_3 = pygame.image.load('img/' + self.player.card_img[2] + '.png').convert()
            screen.blit(player_card_3, (520, 450))

        if self.player_card == 3:
            self.player.calc_hand()
            self.player.display_cards()
            player_card_4 = pygame.image.load('img/' + self.player.card_img[3] + '.png').convert()
            screen.blit(player_card_4, (630, 450))  
            

        if self.player.value > 21:
            show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
            screen.blit(show_dealer_card, (550, 200))
            game_finish('You Busted!!', 500, 200, red)
            time.sleep(2)
            self.play_or_exit()

        self.player.value = 0

        if self.player_card > 4:
            sys.exit()  

       

    def stand(self):
        show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
        screen.blit(show_dealer_card, (550, 200))
        self.blackjack()
        self.dealer.calc_hand() 

        while self.dealer.value < 17:
            dealer_card_3 = pygame.image.load('img/' + self.dealer.card_img[0] + '.png').convert()
            self.dealer.add_card(self.deck.deal())
            self.dealer.display_cards()
            self.dealer.calc_hand()

            screen.blit(dealer_card_3, (700, 200))

            
            
        self.player.calc_hand()

        if self.player.value > self.dealer.value:
            game_finish('You Won!!', 500, 250, green)
            time.sleep(1)
            self.play_or_exit() 
        elif self.player.value < self.dealer.value:
            game_finish('Dealer Won!!', 500, 250, red)
            time.sleep(1)
            self.play_or_exit() 
        else: 
            game_finish('It Is A Tie!', 500, 250, grey)
            time.sleep(1)
            self.play_or_exit()

        if self.dealer.value > 21:
            show_dealer_card = pygame.image.load('img/' + self.dealer.card_img[1] + '.png').convert()
            screen.blit(show_dealer_card, (550, 200))
            game_finish('Dealer Busted!!', 500, 200, red)
            time.sleep(2)
            self.play_or_exit()     


    def exit(self):
        sys.exit()

    def play_or_exit(self):
        game_texts('Play Again Press Deal!', 200, 80)
        time.sleep(1)
        self.player.value = 0
        self.dealer.value = 0
        self.deck = Deck()
        self.dealer = Hand()
        self.player = Hand()
        self.deck.shuffle()
        screen.fill(bg)
        pygame.draw.rect(screen, grey, pygame.Rect(0, 0, 250, 700))
        pygame.display.update()


play_blackjack = Play()

screen.fill(bg)
pygame.draw.rect(screen, grey, pygame.Rect(0, 0, 250, 700))

run = True
while run:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse = pygame.mouse.get_pos()

            if 30 < mouse[0] < 180 and 100 < mouse[1] < 150:
                play_blackjack.deal()

            if 30 < mouse[0] < 180 and 200 < mouse[1] < 250:
                play_blackjack.hit()

            if 30 < mouse[0] < 180 and 300 < mouse[1] < 350:
                play_blackjack.stand()

            if 30 < mouse[0] < 180 and 500 < mouse[1] < 550:
                play_blackjack.exit()   

    button('Deal', 30, 100, 150, 50, light_slot, dark_slot, play_blackjack.deal)
    button('Hit', 30, 200, 150, 50, light_slot, dark_slot, play_blackjack.hit)
    button('Stand', 30, 300, 150, 50, light_slot, dark_slot, play_blackjack.stand)
    button('EXIT', 30, 500, 150, 50, light_slot, dark_slot, play_blackjack.exit)

    pygame.display.flip()                                                                                       
                                                                                                        
                                                                                                    
                                            

