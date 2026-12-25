%% Lesson 0001: atoms, tuples, lists, pattern matching and recursion.
-module(basics).
-export([describe/1, count_texts/1, texts_from/2]).

%% One function, four clauses. The first pattern that matches wins.
describe({text, From, Body}) ->
    io_lib:format("~s says: ~s", [From, Body]);
describe({image, From, Bytes}) when Bytes > 1000000 ->
    io_lib:format("~s sent a big image", [From]);
describe({image, From, _Bytes}) ->
    io_lib:format("~s sent an image", [From]);
describe(_Other) ->
    "something this version doesn't know".

%% Recursion does the job of a loop: one clause for the empty list,
%% the others for a list with a head and a tail.
count_texts([]) ->
    0;
count_texts([{text, _From, _Body} | Rest]) ->
    1 + count_texts(Rest);
count_texts([_Other | Rest]) ->
    count_texts(Rest).

%% A list comprehension: keep the bodies of the texts one person sent.
texts_from(Name, Messages) ->
    [Body || {text, From, Body} <- Messages, From =:= Name].
