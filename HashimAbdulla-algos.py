# This is homwork 3 lab.
# page replacement algorithms
# Hashim Abdulla


reference_string= [0, 1, 4, 0, 2, 3, 0, 1, 0, 2, 3, 4, 2, 3]

frame_size= 4

pages_in_frame= [0,3]

def optimal_algorithm(reference_string, frame_size, pages_in_frame):
    # initialize the pages in frame
    pages_in_frame = pages_in_frame.copy()

    #initialize the number of page faults
    page_faults = 0

    # iterate through the reference string
    for page in reference_string:
        # if the page is non-resident
        if page not in pages_in_frame:
            page_faults += 1
            print ('Current page in frame', pages_in_frame)
            print ('Page fault occurred for page', page)

            #check if frame is not full
            if len(pages_in_frame) < frame_size:
                pages_in_frame.append(page) # put the page into a frame
                print ('Current pages in frame after page fault', pages_in_frame)
            else:
                # if frame is full, find the page that will not be used in the longest time.
                future_access= {}
                for i in range(len(pages_in_frame)):
                    try:
                        future_access[pages_in_frame[i]] = reference_string.index(pages_in_frame[i], reference_string.index(page))

                    except ValueError:
                        future_access[pages_in_frame[i]] = float('inf')

                print('Future access:', future_access)
                # grab the victim page - largest future access value
                victim_page= max(future_access, key=future_access.get)
                print('Victim page is ', victim_page)

                #replace the victim page with the new page
                pages_in_frame.remove(victim_page)
                pages_in_frame.append(page)
                print('Current pages in frames after page fault', pages_in_frame)
    return pages_in_frame

print('Optimal algorithm ----------')
page_faults= optimal_algorithm(reference_string, frame_size, pages_in_frame)
print('Total page faults=', page_faults)



def lru(reference_string, frame_size, pages_in_frame):
    # initialize the pages in frame
    pages_in_frame = pages_in_frame.copy()
    #initialize the number of page faults
    page_faults = 0
    
    for page in reference_string:
        if page in pages_in_frame:
            # Page hit - move to end (most recently used)
            pages_in_frame.remove(page)
            pages_in_frame.append(page)
        else:
            # Page fault
            page_faults += 1
            print('Current pages', pages_in_frame)
            print('Page fault occurred for page', page)
            
            if len(pages_in_frame) < frame_size:
                pages_in_frame.append(page)
            else:
                # Remove least recently used (first in list)
                pages_in_frame.pop(0)
                pages_in_frame.append(page)
            
            print('current pages in frame after page fault', pages_in_frame)
    
    return page_faults

print('LRU Algo-------- ')
page_faults = lru(reference_string, frame_size, pages_in_frame)
print('Total page faults ', page_faults)



def fifo(reference_string, frame_size, pages_in_frame):
    pages_in_frame = pages_in_frame.copy()

    # initialize the number page faults
    page_faults = 0

    for page in reference_string:
        if page not in pages_in_frame:
            page_faults = page_faults + 1
            print('Current pages  ', pages_in_frame)
            print('Page fault page is ', page)

            if len(pages_in_frame) < frame_size:
                pages_in_frame.append(page)
                print('Current pages after page fault', pages_in_frame)
            else:
                pages_in_frame.pop(0)
                pages_in_frame.append(page)
                print('Current pages after page fault', pages_in_frame)
    return page_faults


print('FIFO Algo-------- ')
page_faults = fifo(reference_string, frame_size, pages_in_frame)
print('Total page faults ', page_faults)

# make sure table is hand drawn

# table should be for each diff algo

# 5 points for each tbale ( 3 algos) so 15 pts

