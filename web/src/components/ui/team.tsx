"use client";

import { Marquee } from "./marquee";
import { UserStar } from "lucide-react";
import type { ContentDocument } from "@/types/content";

interface TeamProps {
  members: ContentDocument[];
  language: "ko" | "en";
}

export default function Team({ members, language }: TeamProps) {
  const t = {
    ko: {
      title: "함께하는 동료들",
      desc: "우리는 AI 에이전트 시스템의 동작 원리를 깊이 이해하고 기록하기 위해 모였습니다.",
      quote: "학습한 내용을 투명하게 공유하고 서로의 성장을 돕는 것이 우리의 핵심 가치입니다.",
      role: "신입 엔지니어"
    },
    en: {
      title: "Our Collaborative Team",
      desc: "We are a collective of aspiring engineers focused on recording and understanding AI agent systems.",
      quote: "Sharing our learnings transparently and supporting each other's growth is at our core.",
      role: "Aspiring Engineer"
    }
  }[language];

  return (
    <section className="relative w-full overflow-hidden bg-white py-12 md:py-24 dark:bg-background transition-colors">
      <div>
        <svg
          className="absolute right-0 bottom-0 text-neutral-200 dark:text-neutral-800 opacity-20"
          fill="none"
          height="154"
          viewBox="0 0 460 154"
          width="460"
          xmlns="http://www.w3.org/2000/svg"
        >
          <g clipPath="url(#clip0_494_1104)">
            <path
              d="M-87.463 458.432C-102.118 348.092 -77.3418 238.841 -15.0744 188.274C57.4129 129.408 180.708 150.071 351.748 341.128C278.246 -374.233 633.954 380.602 548.123 42.7707"
              stroke="currentColor"
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth="40"
            />
          </g>
          <defs>
            <clipPath id="clip0_494_1104">
              <rect fill="white" height="154" width="460" />
            </clipPath>
          </defs>
        </svg>
      </div>

      <div className="relative z-10 mx-auto max-w-7xl">
        <div className="mx-auto mb-16 flex max-w-5xl flex-col items-center px-6 text-center lg:px-0">
          <div className="mb-6 flex h-12 w-12 items-center justify-center rounded-xl bg-blue-600 text-white shadow-lg shadow-blue-500/30">
            <UserStar size={24} />
          </div>

          <h1 className="relative mb-4 font-bold text-4xl text-neutral-900 tracking-tight sm:text-5xl dark:text-neutral-100 font-heading">
            {t.title}
            <svg
              className="absolute -top-2 -right-8 -z-10 w-24 text-neutral-200 dark:text-neutral-700"
              fill="currentColor"
              height="86"
              viewBox="0 0 108 86"
              width="108"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path
                d="M38.8484 16.236L15 43.5793L78.2688 15L18.1218 71L93 34.1172L70.2047 65.2739"
                stroke="currentColor"
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth="28"
              />
            </svg>
          </h1>
          <p className="max-w-2xl text-neutral-600 dark:text-neutral-400 text-lg">
            {t.desc}
          </p>
        </div>

        <div className="relative w-full">
          <div className="pointer-events-none absolute top-0 left-0 z-10 h-full w-32 bg-gradient-to-r from-white to-transparent dark:from-background" />
          <div className="pointer-events-none absolute top-0 right-0 z-10 h-full w-32 bg-gradient-to-l from-white to-transparent dark:from-background" />

          <Marquee className="[--gap:1.5rem]" pauseOnHover>
            {members.map((member) => (
              <div
                className="group flex w-64 shrink-0 flex-col px-2"
                key={member.slug}
              >
                <div className="relative h-80 w-full overflow-hidden rounded-2xl bg-neutral-100 dark:bg-neutral-800 border border-neutral-200 dark:border-neutral-700 shadow-sm transition-all duration-300 group-hover:shadow-xl group-hover:-translate-y-2">
                  {member.frontmatter.avatarUrl ? (
                    <img
                      alt={member.title}
                      className="h-full w-full object-cover grayscale transition-all duration-500 group-hover:grayscale-0 group-hover:scale-110"
                      src={member.frontmatter.avatarUrl}
                      loading="lazy"
                    />
                  ) : (
                    <div className="h-full w-full flex items-center justify-center text-4xl font-bold text-neutral-400 bg-neutral-50 dark:bg-neutral-900">
                      {member.title[0]}
                    </div>
                  )}
                  <div className="absolute bottom-0 w-full bg-white/90 backdrop-blur-md p-4 dark:bg-neutral-900/90 border-t border-neutral-100 dark:border-neutral-800">
                    <h3 className="font-bold text-neutral-900 dark:text-neutral-100 font-heading">
                      {member.title}
                    </h3>
                    <p className="text-neutral-600 text-sm dark:text-neutral-400 font-medium">
                      {member.frontmatter.role || t.role}
                    </p>
                  </div>
                </div>
              </div>
            ))}
          </Marquee>
        </div>

        <div className="mx-auto mt-20 max-w-3xl px-6 text-center lg:px-0">
          <p className="mb-8 font-medium text-lg text-neutral-900 leading-relaxed md:text-xl dark:text-neutral-100 italic">
            "{t.quote}"
          </p>
        </div>
      </div>
    </section>
  );
}
