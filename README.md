"# week5python" 

---

# Python OOP Assignment

This project demonstrates **Object-Oriented Programming (OOP)** in Python using classes, inheritance, and polymorphism.

---

## Assignment 1: Design Your Own Class

We created a **Smartphone** class that inherits from a **Device** class.

* **Attributes:** brand, model, storage, battery
* **Methods:**

  * `make_call(number)` → simulates making a call
  * `charge()` → simulates charging the phone
  * `phone_info()` → displays phone details

### Example Usage

```python
phone1 = Smartphone("Apple", "iPhone 14", 128, 80)
print(phone1.phone_info())
phone1.make_call("+254700000000")
```

---

## Activity 2: Polymorphism Challenge

We created a **Vehicle** base class with a `move()` method, then implemented it differently in subclasses:

* **Car.move()** → prints `"🚗 Driving on the road!"`
* **Plane.move()** → prints `"✈️ Flying in the sky!"`
* **Boat.move()** → prints `"⛵ Sailing on the water!"`

### Example Usage

```python
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
```

---

## Outcomes

By completing this assignment, you’ll understand:

* How to design **classes with attributes and methods**
* How to use **constructors (`__init__`)** to initialize objects
* How **inheritance** allows code reuse
* How **polymorphism** lets different classes share the same interface but behave differently

---

![alt text](image-1.png)
![alt text](image.png)


