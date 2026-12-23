// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody extends TeaModel {
    @NameInMap("groupList")
    public java.util.List<ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList> groupList;

    @NameInMap("hasMore")
    public Boolean hasMore;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("success")
    public Boolean success;

    public static ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody self = new ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody setGroupList(java.util.List<ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList> groupList) {
        this.groupList = groupList;
        return this;
    }
    public java.util.List<ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList> getGroupList() {
        return this.groupList;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody setHasMore(Boolean hasMore) {
        this.hasMore = hasMore;
        return this;
    }
    public Boolean getHasMore() {
        return this.hasMore;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList extends TeaModel {
        @NameInMap("archiveOpenTime")
        public Long archiveOpenTime;

        @NameInMap("createTime")
        public Long createTime;

        @NameInMap("groupType")
        public String groupType;

        @NameInMap("openConversationId")
        public String openConversationId;

        @NameInMap("ownerUserId")
        public String ownerUserId;

        @NameInMap("title")
        public String title;

        public static ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList build(java.util.Map<String, ?> map) throws Exception {
            ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList self = new ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList();
            return TeaModel.build(map, self);
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setArchiveOpenTime(Long archiveOpenTime) {
            this.archiveOpenTime = archiveOpenTime;
            return this;
        }
        public Long getArchiveOpenTime() {
            return this.archiveOpenTime;
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setCreateTime(Long createTime) {
            this.createTime = createTime;
            return this;
        }
        public Long getCreateTime() {
            return this.createTime;
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setGroupType(String groupType) {
            this.groupType = groupType;
            return this;
        }
        public String getGroupType() {
            return this.groupType;
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setOpenConversationId(String openConversationId) {
            this.openConversationId = openConversationId;
            return this;
        }
        public String getOpenConversationId() {
            return this.openConversationId;
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setOwnerUserId(String ownerUserId) {
            this.ownerUserId = ownerUserId;
            return this;
        }
        public String getOwnerUserId() {
            return this.ownerUserId;
        }

        public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

    }

}
