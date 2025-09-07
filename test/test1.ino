

int led = 13;

//the setup runs once you press reset   
void setup(){
    pinMode(led, OUTPUT); // initialize digital pin led as an output
}

void loop(){
    digitalWrite(led,HIGH); // turn the led on (HIGH is the voltage level)
    delay(1000);
    digitalWrite(led,LOW);
    delay(1000);
}

