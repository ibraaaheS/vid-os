import os
import urllib.request

U = "https://mistralaiblackforestprod.blob.core.windows.net/images/blackforest"
SETS = {
    "img/v2": {
        5: f"{U}/ee92/3fab/-295/3-45d6-aa91-6826ce4cb758/image.jpg?se=2026-12-06T08%3A44%3A27Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A27Z&ske=2026-12-06T08%3A44%3A27Z&sks=b&skv=2026-02-06&sig=ORT/gDQXUksLzLHycctySM%2B6vw2qYuhzZFRzJ4Vz%2BkQ%3D",
        6: f"{U}/4c1d/8fa3/-5e9/d-4025-a4fc-3abd15c3494e/image.jpg?se=2026-12-06T08%3A44%3A29Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A29Z&ske=2026-12-06T08%3A44%3A29Z&sks=b&skv=2026-02-06&sig=aP8U25xU/Sj6MR4cfaxaKb4ZWW%2Bd020vC3jukRQce/o%3D",
    },
    "img/v3": {
        5: f"{U}/ee54/b17a/-0a3/6-496a-af05-ea349c9122e8/image.jpg?se=2026-12-06T08%3A44%3A24Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A24Z&ske=2026-12-06T08%3A44%3A24Z&sks=b&skv=2026-02-06&sig=zr5wru%2BDMhNdVrv9fgAUqPBpKHKHFxWDB%2BY%2BwG8WJbg%3D",
        6: f"{U}/a78e/77c8/-c0e/f-48af-b9f5-cbdfbc8d0aeb/image.jpg?se=2026-12-06T08%3A44%3A24Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A24Z&ske=2026-12-06T08%3A44%3A24Z&sks=b&skv=2026-02-06&sig=daLMdg4lOZn9qNSOfT78O5TqfIZK7JG5A5%2BWolUA6ww%3D",
    },
    "img/v4": {
        1: f"{U}/a7ee/941a/-b9d/1-4bc9-acd3-2d30fc56bad3/image.jpg?se=2026-12-06T08%3A44%3A36Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A36Z&ske=2026-12-06T08%3A44%3A36Z&sks=b&skv=2026-02-06&sig=WqadwUSP8jx40ngQeiQW4uUutXmyfk8QyQvXYJdfUAk%3D",
        2: f"{U}/c69b/8a99/-330/c-4f5a-bfa1-e70fbd339674/image.jpg?se=2026-12-06T08%3A44%3A38Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A38Z&ske=2026-12-06T08%3A44%3A38Z&sks=b&skv=2026-02-06&sig=ZpjB78fECld3gF0Cr2Pya%2BWsq3Wclse3vuwjGDkUpvA%3D",
        3: f"{U}/fdec/7e6c/-b1f/f-4812-831a-b0ba311da852/image.jpg?se=2026-12-06T08%3A44%3A36Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A36Z&ske=2026-12-06T08%3A44%3A36Z&sks=b&skv=2026-02-06&sig=MWwCqAUCLKDfcquy26DLjx6m5q%2BKLxKf4CKIJEc2g1A%3D",
        4: f"{U}/e5b4/902a/-d59/9-4437-97b3-4eb966edb9b4/image.jpg?se=2026-12-06T08%3A44%3A38Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A38Z&ske=2026-12-06T08%3A44%3A38Z&sks=b&skv=2026-02-06&sig=FDslKZ53Y57gmvChw43m/Q4Epxo1sOelpari/DyJDGY%3D",
        5: f"{U}/b6fd/bd31/-089/9-4034-acf5-5d490ab619d3/image.jpg?se=2026-12-06T08%3A44%3A47Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A47Z&ske=2026-12-06T08%3A44%3A47Z&sks=b&skv=2026-02-06&sig=pU%2B%2B/9O8uY/2fWappjtZ8X3YUPFbttvi9Bk5jkoFYws%3D",
        6: f"{U}/daf2/f356/-f0b/e-44e2-8dab-ec3fe557412d/image.jpg?se=2026-12-06T08%3A44%3A47Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A47Z&ske=2026-12-06T08%3A44%3A47Z&sks=b&skv=2026-02-06&sig=KHnTAxJZMxceBBHi/EXYTGcMNIOEZYX3oHDKxNcK2Wk%3D",
        7: f"{U}/1f48/310d/-ef7/0-406f-8f3f-5b72aa6a14df/image.jpg?se=2026-12-06T08%3A44%3A49Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A49Z&ske=2026-12-06T08%3A44%3A49Z&sks=b&skv=2026-02-06&sig=%2BB46EBl0FFnkB1LtV7aYMR6o7NMLtisN0JtcDUnXyAs%3D",
        8: f"{U}/7a3a/a2c2/-4a2/6-4d57-944a-1a4806418b2c/image.jpg?se=2026-12-06T08%3A44%3A50Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A50Z&ske=2026-12-06T08%3A44%3A50Z&sks=b&skv=2026-02-06&sig=Nn%2BALRKyTf42UKJFjcHmei/PAuuCE6jG0uLJE0iE6S8%3D",
    },
    "img/v5": {
        1: f"{U}/c491/09fb/-5fc/0-4197-b2b2-551ab2412c29/image.jpg?se=2026-12-06T08%3A44%3A57Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A57Z&ske=2026-12-06T08%3A44%3A57Z&sks=b&skv=2026-02-06&sig=BnJ0rnKSMPFwGubCwveLoZnZyah6NG7oUCmHL%2BaMNCE%3D",
        2: f"{U}/7379/04d8/-cdf/1-4746-998c-106c8d2acdee/image.jpg?se=2026-12-06T08%3A44%3A59Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A59Z&ske=2026-12-06T08%3A44%3A59Z&sks=b&skv=2026-02-06&sig=NCpibyqYZVneYPbjfdXseQQ9wvfVceeDbEMYbcq%2BfYo%3D",
        3: f"{U}/9f23/57d6/-bf4/1-4c1d-899f-28403a10751a/image.jpg?se=2026-12-06T08%3A44%3A59Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A59Z&ske=2026-12-06T08%3A44%3A59Z&sks=b&skv=2026-02-06&sig=V0AH4LXoq40LQJ8ZyVIehcxYbSbC5iFI6VVx%2BmYB%2Bx4%3D",
        4: f"{U}/2464/a527/-0df/a-44f3-9aca-c2bffb1a0e5f/image.jpg?se=2026-12-06T08%3A44%3A56Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A44%3A56Z&ske=2026-12-06T08%3A44%3A56Z&sks=b&skv=2026-02-06&sig=xVybSU2pzjA6qvI/nSpG6drTC7b4ZDasCI7Bv2zrOIQ%3D",
        5: f"{U}/0c80/9f32/-a46/c-4b62-a451-872458941d6e/image.jpg?se=2026-12-06T08%3A45%3A07Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A07Z&ske=2026-12-06T08%3A45%3A07Z&sks=b&skv=2026-02-06&sig=ZQWzIxDkThSX53p6YdidUkzm85L5qtphYM4BzR/e3nM%3D",
        6: f"{U}/e580/a89b/-1e2/9-44dc-9f0e-053c8a3f5e6e/image.jpg?se=2026-12-06T08%3A45%3A09Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A09Z&ske=2026-12-06T08%3A45%3A09Z&sks=b&skv=2026-02-06&sig=kj2JwyjShR/bmxEM2V6zEiZxMoI8P26m17JZsbMCAnY%3D",
        7: f"{U}/5b88/0bca/-4c6/6-48b1-b5ad-9e85e0534837/image.jpg?se=2026-12-06T08%3A45%3A06Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A06Z&ske=2026-12-06T08%3A45%3A06Z&sks=b&skv=2026-02-06&sig=fv8jSA2oQKkWm8KxjNsbRQ27AMqE9hlgJiiu6C%2BstSg%3D",
        8: f"{U}/48a2/194b/-519/6-489b-bb5e-c5c4cb2ef899/image.jpg?se=2026-12-06T08%3A45%3A09Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A09Z&ske=2026-12-06T08%3A45%3A09Z&sks=b&skv=2026-02-06&sig=DHm7H3EnA4zWF7lQnviru5jNVgVwKZ4dAR5JdmCdpfA%3D",
    },
    "img/v6": {
        1: f"{U}/7888/9f0f/-b7c/5-4ad5-b4ba-5c8da9349614/image.jpg?se=2026-12-06T08%3A45%3A20Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A20Z&ske=2026-12-06T08%3A45%3A20Z&sks=b&skv=2026-02-06&sig=bN3kVzcETppTXuXRoApcr7cjdb7RIZW3Ss6q3B0KbJM%3D",
        2: f"{U}/9329/8143/-a38/e-46c1-9d0f-d70c49d58d97/image.jpg?se=2026-12-06T08%3A45%3A22Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A22Z&ske=2026-12-06T08%3A45%3A22Z&sks=b&skv=2026-02-06&sig=gXQFTKyTaXkbPdUWtE2VYTeNOXCxbPDMSy%2BGqet0ghI%3D",
        3: f"{U}/c35e/25b8/-8cb/7-42c9-a801-9de877eeaba1/image.jpg?se=2026-12-06T08%3A45%3A23Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A23Z&ske=2026-12-06T08%3A45%3A23Z&sks=b&skv=2026-02-06&sig=z7dCHGTNde%2B4PPPpkrDdBgX/h%2B0fmU5e94E6RB%2BcCcc%3D",
        4: f"{U}/9208/7d3d/-5d0/0-4e7f-9563-64fc7c7390ed/image.jpg?se=2026-12-06T08%3A45%3A20Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A20Z&ske=2026-12-06T08%3A45%3A20Z&sks=b&skv=2026-02-06&sig=BfLs4XuN%2BxPuiweM3mebEuWkW/QZUCC5H1fSxxzDpH4%3D",
        5: f"{U}/6140/2b35/-0c1/b-4c41-8104-8c5530cd1d04/image.jpg?se=2026-12-06T08%3A45%3A30Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A30Z&ske=2026-12-06T08%3A45%3A30Z&sks=b&skv=2026-02-06&sig=IobEOc0R4R79/cAdc6JqoWs5qwbQO6gjm2PR561ILuw%3D",
        6: f"{U}/9a8e/14c9/-c8b/5-48ce-a73c-44518e7b2f73/image.jpg?se=2026-12-06T08%3A45%3A34Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A34Z&ske=2026-12-06T08%3A45%3A34Z&sks=b&skv=2026-02-06&sig=SJLIF7WepsByOPcXeyZj1/o0ItL9/DRItJuFsc0h1%2BE%3D",
        7: f"{U}/47ab/15b7/-5af/d-42d1-8003-de3813efa6a0/image.jpg?se=2026-12-06T08%3A45%3A32Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A32Z&ske=2026-12-06T08%3A45%3A32Z&sks=b&skv=2026-02-06&sig=9K6WWG9c8Wgf6AjP%2B%2BmV99TTURbM0VeN9vw1Hajyqys%3D",
        8: f"{U}/c126/2070/-25f/1-4dfe-9cd3-7ce5ca497747/image.jpg?se=2026-12-06T08%3A45%3A32Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A32Z&ske=2026-12-06T08%3A45%3A32Z&sks=b&skv=2026-02-06&sig=NPSgjcE5KxqyBIxAluC3ZzCoTA8%2Br7Vv/EHiQmLDIg8%3D",
    },
    "img/v7": {
        1: f"{U}/f31f/1a5a/-f65/1-462e-9d2f-18a41bf34bd6/image.jpg?se=2026-12-06T08%3A45%3A44Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A44Z&ske=2026-12-06T08%3A45%3A44Z&sks=b&skv=2026-02-06&sig=0RqhGYtnDjIV49mudKCK1feRunJK4TKEZ7HsgJCUB1g%3D",
        2: f"{U}/40db/a9c1/-0e2/a-4ad5-a229-54ac1fac3b19/image.jpg?se=2026-12-06T08%3A45%3A42Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A42Z&ske=2026-12-06T08%3A45%3A42Z&sks=b&skv=2026-02-06&sig=GvD53Vyb0vXBLKKKRXs4n0mFitnyCJT%2BTEB%2BD0umGLc%3D",
        3: f"{U}/cfd3/9bf7/-e2b/2-4531-95a7-7bd6457343b2/image.jpg?se=2026-12-06T08%3A45%3A44Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A44Z&ske=2026-12-06T08%3A45%3A44Z&sks=b&skv=2026-02-06&sig=t12NYjKs52uqf5D0qOP96l31rR66NuBeuI9tZnlqTKQ%3D",
        4: f"{U}/1a1a/226f/-c5a/e-4a31-b5bb-794b186c239e/image.jpg?se=2026-12-06T08%3A45%3A41Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A41Z&ske=2026-12-06T08%3A45%3A41Z&sks=b&skv=2026-02-06&sig=YdgMqyXVF4x6oTbyTqg0w24lEg6C5waFboD/m0dPBsg%3D",
        5: f"{U}/8a6b/06dd/-9d6/a-410a-b304-ed8e7c744a00/image.jpg?se=2026-12-06T08%3A45%3A50Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A50Z&ske=2026-12-06T08%3A45%3A50Z&sks=b&skv=2026-02-06&sig=IpoHsquJjvCPTK%2BpFxS6QgYjk%2BQXg4Fiw0GSzq3Blwo%3D",
        6: f"{U}/27a0/5908/-f3c/e-419b-85e7-05e4871f04b5/image.jpg?se=2026-12-06T08%3A45%3A51Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A51Z&ske=2026-12-06T08%3A45%3A51Z&sks=b&skv=2026-02-06&sig=/aIZPK1D856cxKUZZ6PkJjo8rnzO7PkDbIuIKmZlw%2Bw%3D",
    },
    "img/v8": {
        1: f"{U}/f186/5beb/-2a9/7-41a2-abe4-a5807a1d3cbf/image.jpg?se=2026-12-06T08%3A45%3A54Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A54Z&ske=2026-12-06T08%3A45%3A54Z&sks=b&skv=2026-02-06&sig=zX%2B14h1usDXKh03jTMMLvfoRHnJYOuk2iYj0vXVjGk8%3D",
        2: f"{U}/5519/6f10/-f94/f-4b48-88ea-14781032cc09/image.jpg?se=2026-12-06T08%3A45%3A53Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A45%3A53Z&ske=2026-12-06T08%3A45%3A53Z&sks=b&skv=2026-02-06&sig=t1pBb32ggUPGSAUsPgvJoLWu7999fbaI7jCPWHjhMLw%3D",
        3: f"{U}/6e31/e877/-1e3/8-4c7d-8a6b-ff8b225f8d12/image.jpg?se=2026-12-06T08%3A46%3A00Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A46%3A00Z&ske=2026-12-06T08%3A46%3A00Z&sks=b&skv=2026-02-06&sig=SgtGO011e7UXCJjXUNiVaUJym0bM/ZzgIRYUXyc7JcY%3D",
        4: f"{U}/8104/edee/-6c3/a-4088-88f1-0fe978cc54b6/image.jpg?se=2026-12-06T08%3A46%3A03Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A46%3A03Z&ske=2026-12-06T08%3A46%3A03Z&sks=b&skv=2026-02-06&sig=AQf9wr5vxYUZaODOeJ2K5nbBfcb1U8kc/v5ROSW4cDI%3D",
        5: f"{U}/6eaa/8148/-dff/5-4a1c-bded-b36acfa529de/image.jpg?se=2026-12-06T08%3A46%3A02Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A46%3A02Z&ske=2026-12-06T08%3A46%3A02Z&sks=b&skv=2026-02-06&sig=u5kAoJHG4HpLsD8uuwOn2prVBoNHLqpxtSl0Lqpc1dc%3D",
        6: f"{U}/04ce/16d6/-760/d-42db-80c0-eea48fd94482/image.jpg?se=2026-12-06T08%3A46%3A00Z&sp=r&sv=2026-02-06&sr=b&skoid=8aae9820-8683-45ec-b557-e441def5aa94&sktid=4fbc1168-2984-4d17-af19-ac5138c2378e&skt=2026-12-06T07%3A46%3A00Z&ske=2026-12-06T08%3A46%3A00Z&sks=b&skv=2026-02-06&sig=alV6N79xa7t7oeW7KYUMDOBPvF5Zk7qCsDCGlfMgUR4%3D",
    },
}

for d, files in SETS.items():
    os.makedirs(d, exist_ok=True)
    for i, url in files.items():
        path = f"{d}/{i}.jpg"
        if os.path.exists(path):
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(path, "wb").write(data)
        print(path, len(data), flush=True)
print("done")
