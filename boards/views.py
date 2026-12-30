from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods

from .forms import DeskBoardForm
from .models import DeskBoard


@login_required
def board_list(request):
    """Display the customer's own DeskBoards."""

    boards = DeskBoard.objects.filter(owner=request.user)

    return render(
        request,
        'boards/board_list.html',
        {'boards': boards}
    )


@login_required
def board_detail(request, board_id):
    """Display an individual DeskBoard belonging to the customer."""

    board = get_object_or_404(
        DeskBoard,
        pk=board_id,
        owner=request.user
    )

    return render(
        request,
        'boards/board_detail.html',
        {'board': board}
    )


@login_required
@require_http_methods(['GET', 'POST'])
def create_board(request):
    """Create a new DeskBoard for the logged-in customer."""

    if request.method == 'POST':
        form = DeskBoardForm(request.POST)

        if form.is_valid():
            board = form.save(commit=False)
            board.owner = request.user
            board.save()
            form.save_m2m()

            messages.success(
                request,
                'Your DeskBoard has been created.'
            )

            return redirect('board_detail', board_id=board.id)

    else:
        form = DeskBoardForm()

    return render(
        request,
        'boards/board_form.html',
        {'form': form, 'page_title': 'Create a DeskBoard'}
    )


@login_required
@require_http_methods(['GET', 'POST'])
def edit_board(request, board_id):
    """Allow customers to edit their own DeskBoards."""

    board = get_object_or_404(
        DeskBoard,
        pk=board_id,
        owner=request.user
    )

    if request.method == 'POST':
        form = DeskBoardForm(request.POST, instance=board)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your DeskBoard has been updated.'
            )

            return redirect('board_detail', board_id=board.id)

    else:
        form = DeskBoardForm(instance=board)

    return render(
        request,
        'boards/board_form.html',
        {
            'form': form,
            'board': board,
            'page_title': 'Edit your DeskBoard',
        }
    )


@login_required
@require_http_methods(['GET', 'POST'])
def delete_board(request, board_id):
    """Allow customers to delete their own DeskBoards."""

    board = get_object_or_404(
        DeskBoard,
        pk=board_id,
        owner=request.user
    )

    if request.method == 'POST':
        board.delete()

        messages.success(
            request,
            'Your DeskBoard has been deleted.'
        )

        return redirect('board_list')

    return render(
        request,
        'boards/board_confirm_delete.html',
        {'board': board}
    )
