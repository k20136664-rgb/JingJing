import pygame
class Tile:
    def __init__(self, x, y, fruit,layer=0,z=None):
        self.x = x
        self.y = y
        self.fruit = fruit
        self.size=80
        self.layer=layer
        if z is None:
            self.z=layer
        else:
            self.z=z

        self.colors={
            "watermelon": (120, 200, 120),
            "strawberry": (255, 140, 140),
            "blueberry": (140, 160, 255),
            "lychee": (245, 220, 220),
            "mango": (255, 190, 80),
            "grape": (170, 120, 220),
            "pineapple": (245, 220, 90)
        }

        self.labels = {
            "watermelon": "WM",
            "strawberry": "ST",
            "blueberry": "BB",
            "lychee": "LY",
            "mango": "MG",
            "grape": "GR",
            "pineapple": "PA"
        }

        self.font = pygame.font.SysFont(None, 28)

    def draw(self, screen,available=True):

        #OUTER white card
        pygame.draw.rect(screen,
                         (255,255,255),
                         (self.x,self.y,self.size,self.size),
                         border_radius=12
                         )

       #inner fruit color
        if available:
            inner_color=self.colors[self.fruit]

        else:
            c=self.colors[self.fruit]
            inner_color = (c[0] // 3, c[1] // 3, c[2] // 3)

        pygame.draw.rect(
            screen,
            inner_color,
            (self.x+6,self.y+6,self.size-12,self.size-12)
        )
        #white border so the tiles took more like cards
        pygame.draw .rect(
            screen,(255,255,255),(self.x,self.y,self.size,self.size),2
        )

        #fruit lable text
        text = self.font.render(self.labels[self.fruit], True, (30, 30, 30))
        text_rect = text.get_rect(center=(self.x + self.size // 2, self.y + self.size // 2))
        screen.blit(text, text_rect)

    def is_clicked(self,mouse_pos):

        mx,my = mouse_pos

        return (self.x<=mx<=(self.x+self.size)
                and
                self.y<=my<=(self.y+self.size))

    def overlaps(self,other_tile):
        return (self.x<other_tile.x+other_tile.size
                and self.x+self.size>other_tile.x
                and self.y<other_tile.y+other_tile.size
                and self.y+self.size>other_tile.y)
