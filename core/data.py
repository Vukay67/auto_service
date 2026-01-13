cars = [
    {"id": "CAR001", "price": 12000, "color": "Red", "mileage": 50000, "model": "Civic", "company": "Honda", "image": "https://d1hv7ee95zft1i.cloudfront.net/custom/blog-post-photo/gallery/honda-civic-rs-turbo-rallye-red-5e44cb9296e00.jpg"},
    {"id": "CAR002", "price": 15000, "color": "Blue", "mileage": 40000, "model": "Corolla", "company": "Toyota", "image": "https://cdn.motor1.com/images/mgl/bgmN9m/0:572:4174:3128/2024-toyota-gr-corolla-circuit-edition-blue-flame.webp"},
    {"id": "CAR003", "price": 25000, "color": "Black", "mileage": 30000, "model": "Model 3", "company": "Tesla", "image": "https://unpluggedperformance.com/wp-content/uploads/2024/08/Tesla-Model-3-Performance-UP-03-forged-wheels-by-Unplugged-Performance-Image-9.jpg"},
    {"id": "CAR004", "price": 22000, "color": "White", "mileage": 25000, "model": "Accord", "company": "Honda", "image": "https://www.edmunds.com/assets/m/for-sale/b6-1hgcv1f53ka149587/img-1-600x400.jpg"},
    {"id": "CAR005", "price": 18000, "color": "Silver", "mileage": 60000, "model": "Camry", "company": "Toyota", "image": "https://static.toyotabharat.com/images/showroom/new-camry/engine-force-516x253.jpg"},
    {"id": "CAR006", "price": 35000, "color": "Gray", "mileage": 15000, "model": "X5", "company": "BMW", "image": "https://oscarjacobs.co.uk/wp-content/uploads/2022/02/11-X5-45e.jpg"},
    {"id": "CAR007", "price": 27000, "color": "Blue", "mileage": 20000, "model": "Q5", "company": "Audi", "image": "https://m.atcdn.co.uk/vms/media/c3c8cef9673f424e850781cca06b1409.jpg"},
    {"id": "CAR008", "price": 29000, "color": "Red", "mileage": 18000, "model": "CX-5", "company": "Mazda", "image": "https://assets.autobuzz.my/wp-content/uploads/2016/11/16132813/2017-Mazda-CX-5-Skyactiv-22.jpg"},
    {"id": "CAR009", "price": 16000, "color": "Green", "mileage": 45000, "model": "Sentra", "company": "Nissan", "image": "https://cs.copart.com/v1/AUTH_svc.pdoc00001/lpp/1024/08672fef6cb245f9afaa503c638cb04e_hrs.jpg"},
    {"id": "CAR010", "price": 14000, "color": "Black", "mileage": 55000, "model": "Elantra", "company": "Hyundai", "image": "https://stimg.cardekho.com/images/carexteriorimages/930x620/Hyundai/Elantra/7888/1636975889286/front-left-side-47.jpg"},
    {"id": "CAR011", "price": 13000, "color": "White", "mileage": 62000, "model": "Focus", "company": "Ford", "image": "https://www.carscoops.com/wp-content/uploads/2018/10/15b2e1b9-2009-ford-focus-rs-mk2-1.jpg"},
    {"id": "CAR012", "price": 31000, "color": "Blue", "mileage": 12000, "model": "A4", "company": "Audi", "image": "https://cdn.dealeraccelerate.com/vanguard/1/28100/1404833/1920x1440/2020-audi-a4-premium-45-quattro-s-line"},
    {"id": "CAR013", "price": 28000, "color": "Gray", "mileage": 22000, "model": "3 Series", "company": "BMW", "image": "https://cdn.motor1.com/images/mgl/Mz0Kp/s1/2019-bmw-3-series-sedan-dravite-gray-metallic.webp"},
    {"id": "CAR014", "price": 33000, "color": "White", "mileage": 10000, "model": "C Class", "company": "Mercedes", "image": "https://vehicle-images.dealerinspire.com/5bf7-11001114/W1KAF4GB2SR275956/69c63d51506b9a41bc1d875c775aef12.jpg"},
    {"id": "CAR015", "price": 9000, "color": "Yellow", "mileage": 70000, "model": "Versa", "company": "Nissan", "image": "https://cdn.iqcars.io/img/CarAttachmentsDetail/1737311028341.6313CMP_%D9%A2%D9%A0%D9%A2%D9%A5%D9%A0%D9%A1%D9%A1%D9%A9%D9%A2%D9%A0%D9%A5%D9%A1%D9%A4%D9%A0%D9%A2%D9%A3%D9%A9_out.jpg"},
    {"id": "CAR016", "price": 20000, "color": "Blue", "mileage": 32000, "model": "Rav4", "company": "Toyota", "image": "https://lp-auto-assets.s3.amazonaws.com/23/toyota/RAV4/M3/header.jpg"},
    {"id": "CAR017", "price": 24000, "color": "Black", "mileage": 28000, "model": "CR-V", "company": "Honda", "image": "https://www.carscoops.com/wp-content/uploads/2022/06/Honda-CR-V-a.jpg"},
    {"id": "CAR018", "price": 26000, "color": "Silver", "mileage": 26000, "model": "Tucson", "company": "Hyundai", "image": "https://vehicle-images.dealerinspire.com/b688-110009670/KM8JEDD17SU317295/76f04771f9add42f40ee64e9a791ac8f.png"},
    {"id": "CAR019", "price": 37000, "color": "Black", "mileage": 9000, "model": "Explorer", "company": "Ford", "image": "https://static.overfuel.com/photos/12/116682/image-1.webp"},
    {"id": "CAR020", "price": 42000, "color": "Red", "mileage": 5000, "model": "Model Y", "company": "Tesla", "image": "https://www.edmunds.com/assets/m/cs/cms/030987c2-78ad-446c-920d-0235a13d2977/2026-tesla-model-y-performance_1280.jpg"},
    {"id": "CAR021", "price": 8000, "color": "Green", "mileage": 88000, "model": "Accent", "company": "Hyundai", "image": "https://media.drive.com.au/obj/tx_q:50,rs:auto:1920:1080:1/driveau/private/ca-s3/2011/08/Accent-Elite-Exterior-001low-res-625x416"},
    {"id": "CAR022", "price": 11000, "color": "Blue", "mileage": 73000, "model": "Fiesta", "company": "Ford", "image": "https://i.ytimg.com/vi/Uaj6H2W0dzg/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLDjvB2LegaoEfwhKFmKFNPA6Yp5Wg"},
    {"id": "CAR023", "price": 29000, "color": "White", "mileage": 20000, "model": "Golf", "company": "Volkswagen", "image": "https://img.autocarindia.com/mmv_images/colors/20250505053556_VW_Golf_GTI_Oryx_White_Premium_Mother_of_Pearl_Black[1].jpg?w=640&q=75"},
    {"id": "CAR024", "price": 32000, "color": "Gray", "mileage": 15000, "model": "Passat", "company": "Volkswagen", "image": "https://hips.hearstapps.com/hmg-prod/amv-prod-cad-assets/images/13q3/535800/2014-volkswagen-passat-18t-tsi-sel-photo-562913-s-986x603.jpg?fill=2:1&resize=640:*"},
    {"id": "CAR025", "price": 27000, "color": "Black", "mileage": 31000, "model": "Optima", "company": "Kia", "image": "https://www.copilotsearch.com/uploads/640px-kia_optima_-jf-.webp"},
    {"id": "CAR026", "price": 21000, "color": "Red", "mileage": 35000, "model": "Sportage", "company": "Kia", "image": "https://www.lloydmotorgroup.com/VehicleLibrary/6093-nLrJemySrUiT7KvFZI1Ig.jpg?height=648.75&heightratio=0.75&mode=crop&upscale=true&width=865"},
    {"id": "CAR027", "price": 36000, "color": "Blue", "mileage": 14000, "model": "Pilot", "company": "Honda", "image": "https://i.ytimg.com/vi/7JlzM-ak5dM/sddefault.jpg"},
    {"id": "CAR028", "price": 45000, "color": "Silver", "mileage": 8000, "model": "X3", "company": "BMW", "image": "https://cdn.images.autoexposure.co.uk/AETA29260/AETV31336297_1e.jpg"},
    {"id": "CAR029", "price": 48000, "color": "Black", "mileage": 6000, "model": "GLE", "company": "Mercedes", "image": "https://f7432d8eadcf865aa9d9-9c672a3a4ecaaacdf2fee3b3e6fd2716.ssl.cf3.rackcdn.com/C3732/U203/IMG_8866-large.jpg"},
    {"id": "CAR030", "price": 5000, "color": "Yellow", "mileage": 95000, "model": "Yaris", "company": "Toyota", "image": "https://img2.icarcdn.com/02192381/main-l_%E0%B8%A3%E0%B8%96%E0%B8%A1%E0%B8%B7%E0%B8%AD%E0%B8%AA%E0%B8%AD%E0%B8%87-one2car-toyota-yaris-trd-sportivo-hatchback-thailand_448af8f1-effd-4d83-907c-ef0b8b005447.jpg.webp?smia=xTM"},
]

bought_cars = [
    {
        "id": "CAR003",
        "model": "Model 3",
        "company": "Tesla",
        "buy_price": 24500,
        "mileage": 32000,
        "buy_date": "2024-06-12",
        "image": "https://unpluggedperformance.com/wp-content/uploads/2024/08/Tesla-Model-3-Performance-UP-03-forged-wheels-by-Unplugged-Performance-Image-9.jpg"
    },
    {
        "id": "CAR008",
        "model": "CX-5",
        "company": "Mazda",
        "buy_price": 28500,
        "mileage": 21000,
        "buy_date": "2024-07-01",
        "image": "https://assets.autobuzz.my/wp-content/uploads/2016/11/16132813/2017-Mazda-CX-5-Skyactiv-22.jpg"

    },
    {
        "id": "CAR014",
        "model": "C Class",
        "company": "Mercedes",
        "buy_price": 33000,
        "mileage": 12000,
        "buy_date": "2024-07-20",
        "image": "https://vehicle-images.dealerinspire.com/5bf7-11001114/W1KAF4GB2SR275956/69c63d51506b9a41bc1d875c775aef12.jpg"
    },
    {
        "id": "CAR017",
        "model": "CR-V",
        "company": "Honda",
        "buy_price": 23500,
        "mileage": 29500,
        "buy_date": "2024-08-05",
        "image": "https://www.carscoops.com/wp-content/uploads/2022/06/Honda-CR-V-a.jpg"
    },
    {
        "id": "CAR020",
        "model": "Model Y",
        "company": "Tesla",
        "buy_price": 41500,
        "mileage": 6000,
        "buy_date": "2024-09-10",
        "image": "https://www.edmunds.com/assets/m/cs/cms/030987c2-78ad-446c-920d-0235a13d2977/2026-tesla-model-y-performance_1280.jpg"
    },
    {
        "id": "CAR025",
        "model": "Optima",
        "company": "Kia",
        "buy_price": 26500,
        "mileage": 34000,
        "buy_date": "2024-10-02",
        "image": "https://www.copilotsearch.com/uploads/640px-kia_optima_-jf-.webp"
    }
]

buy_car = []