Attribute VB_Name = "DissertationMath"
Option Explicit

Public Sub CambriaMath11()
    Dim doc As Word.Document
    Dim firstPart As Word.Range, part As Word.Range
    Dim changed As Long, wasUpdating As Boolean
    Dim problem As String

    If Documents.Count = 0 Then Exit Sub
    Set doc = ActiveDocument
    If doc.ReadOnly Or doc.ProtectionType <> wdNoProtection Then
        MsgBox "Open an editable copy first.", vbExclamation
        Exit Sub
    End If
    If MsgBox("Set all Cambria Math sizes to 11 pt in " & doc.Name & _
        "?" & vbCrLf & "Comments are skipped. Check the result before saving.", _
        vbYesNo + vbQuestion + vbDefaultButton2, "Chapter formatting") <> vbYes Then Exit Sub

    wasUpdating = Application.ScreenUpdating
    On Error GoTo Failed
    Application.ScreenUpdating = False
    For Each firstPart In doc.StoryRanges
        If firstPart.StoryType <> wdCommentsStory Then
            Set part = firstPart.Duplicate
            Do While Not (part Is Nothing)
                FormatMathInStory part, changed
                Set part = part.NextStoryRange
            Loop
        End If
    Next firstPart
    Application.ScreenUpdating = wasUpdating
    MsgBox "Cambria Math ranges resized: " & changed & vbCrLf & _
        "Check an equation and the adjacent text before saving.", vbInformation
    Exit Sub

Failed:
    problem = Err.Description
    Application.ScreenUpdating = wasUpdating
    MsgBox "Stopped after resizing " & changed & " ranges. " & problem & _
        vbCrLf & "Review any partial changes before saving.", vbExclamation
End Sub

Private Sub FormatMathInStory(ByVal part As Word.Range, ByRef changed As Long)
    Dim equation As Word.OMath
    Dim hit As Word.Range
    Dim pos As Long, stopAt As Long

    ' Cover inline and displayed Word equations, including mixed-font equations.
    For Each equation In part.OMaths
        ResizeMathOnly equation.Range, changed
    Next equation

    ' Find text formatted as Cambria Math outside equation objects as well.
    Set hit = part.Duplicate
    pos = part.Start
    stopAt = part.End
    Do While pos < stopAt
        hit.SetRange Start:=pos, End:=stopAt
        With hit.Find
            .ClearFormatting
            .Text = ""
            .Font.Name = "Cambria Math"
            .Format = True
            .Forward = True
            .Wrap = wdFindStop
            .MatchWildcards = False
            .MatchWholeWord = False
            .MatchSoundsLike = False
            .MatchAllWordForms = False
            If Not .Execute Then Exit Do
        End With
        If hit.Start < pos Or hit.End <= pos Or hit.End > stopAt Then Exit Do
        pos = hit.End
        ResizeMathOnly hit, changed
    Loop
End Sub

Private Sub ResizeMathOnly(ByVal piece As Word.Range, ByRef changed As Long)
    Dim ch As Word.Range
    If piece.End <= piece.Start Then Exit Sub
    If StrComp(piece.Font.Name, "Cambria Math", vbTextCompare) = 0 Then
        If piece.Font.Size <> 11 Then
            piece.Font.Size = 11
            changed = changed + 1
        End If
    Else
        ' Never resize a mixed-font range as a whole.
        For Each ch In piece.Characters
            If StrComp(ch.Font.Name, "Cambria Math", vbTextCompare) = 0 Then
                If ch.Font.Size <> 11 Then
                    ch.Font.Size = 11
                    changed = changed + 1
                End If
            End If
        Next ch
    End If
End Sub
