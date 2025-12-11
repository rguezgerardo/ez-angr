#pragma once
#include <stdint.h>
#define UQ(x) ((uint8_t)((x)&0xFF))
#define RL(x,s) (UQ((UQ(x)<<((s)&7))|(UQ(x)>>(8-((s)&7)))))
#define RR(x,s) (UQ((UQ(x)>>((s)&7))|(UQ(x)<<(8-((s)&7)))))
#define MX(a,b) ((uint8_t)((~(uint8_t)(a)&(uint8_t)(b))|((uint8_t)(a)&(~(uint8_t)(b)))))
#define ENCB(ch,k,r) UQ(RL(UQ(ch)^UQ(k),(r)))
#define DECB(b,k,r) UQ(MX(RR(UQ(b),(r)),UQ(k)))
#define IDX (((3*7)+1-21))
#define L0 15
#define K0 0x3C
#define R0 5
static const uint8_t A0[L0]={ENCB('c',K0,R0),ENCB('t',K0,R0),ENCB('f',K0,R0),ENCB('{',K0,R0),ENCB('d',K0,R0),ENCB('e',K0,R0),ENCB('c',K0,R0),ENCB('o',K0,R0),ENCB('y',K0,R0),ENCB('_',K0,R0),ENCB('o',K0,R0),ENCB('n',K0,R0),ENCB('e',K0,R0),ENCB('}',K0,R0)};
#define L1 22
#define K1 0xA7
#define R1 3
static const uint8_t A1[L1]={ENCB('c',K1,R1),ENCB('t',K1,R1),ENCB('f',K1,R1),ENCB('{',K1,R1),ENCB('t',K1,R1),ENCB('h',K1,R1),ENCB('i',K1,R1),ENCB('s',K1,R1),ENCB('_',K1,R1),ENCB('i',K1,R1),ENCB('s',K1,R1),ENCB('_',K1,R1),ENCB('y',K1,R1),ENCB('o',K1,R1),ENCB('u',K1,R1),ENCB('r',K1,R1),ENCB('_',K1,R1),ENCB('f',K1,R1),ENCB('l',K1,R1),ENCB('a',K1,R1),ENCB('g',K1,R1),ENCB('}',K1,R1)};
#define L2 17
#define K2 0x91
#define R2 2
static const uint8_t A2[L2]={ENCB('c',K2,R2),ENCB('t',K2,R2),ENCB('f',K2,R2),ENCB('{',K2,R2),ENCB('l',K2,R2),ENCB('o',K2,R2),ENCB('r',K2,R2),ENCB('e',K2,R2),ENCB('m',K2,R2),ENCB('_',K2,R2),ENCB('i',K2,R2),ENCB('p',K2,R2),ENCB('s',K2,R2),ENCB('u',K2,R2),ENCB('m',K2,R2),ENCB('}',K2,R2)};
#define L3 18
#define K3 0x6D
#define R3 7
static const uint8_t A3[L3]={ENCB('c',K3,R3),ENCB('t',K3,R3),ENCB('f',K3,R3),ENCB('{',K3,R3),ENCB('a',K3,R3),ENCB('n',K3,R3),ENCB('o',K3,R3),ENCB('t',K3,R3),ENCB('h',K3,R3),ENCB('e',K3,R3),ENCB('r',K3,R3),ENCB('_',K3,R3),ENCB('d',K3,R3),ENCB('e',K3,R3),ENCB('c',K3,R3),ENCB('o',K3,R3),ENCB('y',K3,R3),ENCB('}',K3,R3)};

