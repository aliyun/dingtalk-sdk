// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class ListOrgOuterMembersResponseBody extends TeaModel {
    @NameInMap("hasMore")
    public Boolean hasMore;

    @NameInMap("items")
    public java.util.List<ListOrgOuterMembersResponseBodyItems> items;

    @NameInMap("nextToken")
    public String nextToken;

    public static ListOrgOuterMembersResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListOrgOuterMembersResponseBody self = new ListOrgOuterMembersResponseBody();
        return TeaModel.build(map, self);
    }

    public ListOrgOuterMembersResponseBody setHasMore(Boolean hasMore) {
        this.hasMore = hasMore;
        return this;
    }
    public Boolean getHasMore() {
        return this.hasMore;
    }

    public ListOrgOuterMembersResponseBody setItems(java.util.List<ListOrgOuterMembersResponseBodyItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<ListOrgOuterMembersResponseBodyItems> getItems() {
        return this.items;
    }

    public ListOrgOuterMembersResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public static class ListOrgOuterMembersResponseBodyItems extends TeaModel {
        @NameInMap("createdTime")
        public String createdTime;

        @NameInMap("dentryUuid")
        public String dentryUuid;

        @NameInMap("memberId")
        public String memberId;

        @NameInMap("memberName")
        public String memberName;

        @NameInMap("memberRoleId")
        public String memberRoleId;

        @NameInMap("memberType")
        public String memberType;

        @NameInMap("nodeName")
        public String nodeName;

        @NameInMap("outsideCorpId")
        public String outsideCorpId;

        @NameInMap("updatedTime")
        public String updatedTime;

        public static ListOrgOuterMembersResponseBodyItems build(java.util.Map<String, ?> map) throws Exception {
            ListOrgOuterMembersResponseBodyItems self = new ListOrgOuterMembersResponseBodyItems();
            return TeaModel.build(map, self);
        }

        public ListOrgOuterMembersResponseBodyItems setCreatedTime(String createdTime) {
            this.createdTime = createdTime;
            return this;
        }
        public String getCreatedTime() {
            return this.createdTime;
        }

        public ListOrgOuterMembersResponseBodyItems setDentryUuid(String dentryUuid) {
            this.dentryUuid = dentryUuid;
            return this;
        }
        public String getDentryUuid() {
            return this.dentryUuid;
        }

        public ListOrgOuterMembersResponseBodyItems setMemberId(String memberId) {
            this.memberId = memberId;
            return this;
        }
        public String getMemberId() {
            return this.memberId;
        }

        public ListOrgOuterMembersResponseBodyItems setMemberName(String memberName) {
            this.memberName = memberName;
            return this;
        }
        public String getMemberName() {
            return this.memberName;
        }

        public ListOrgOuterMembersResponseBodyItems setMemberRoleId(String memberRoleId) {
            this.memberRoleId = memberRoleId;
            return this;
        }
        public String getMemberRoleId() {
            return this.memberRoleId;
        }

        public ListOrgOuterMembersResponseBodyItems setMemberType(String memberType) {
            this.memberType = memberType;
            return this;
        }
        public String getMemberType() {
            return this.memberType;
        }

        public ListOrgOuterMembersResponseBodyItems setNodeName(String nodeName) {
            this.nodeName = nodeName;
            return this;
        }
        public String getNodeName() {
            return this.nodeName;
        }

        public ListOrgOuterMembersResponseBodyItems setOutsideCorpId(String outsideCorpId) {
            this.outsideCorpId = outsideCorpId;
            return this;
        }
        public String getOutsideCorpId() {
            return this.outsideCorpId;
        }

        public ListOrgOuterMembersResponseBodyItems setUpdatedTime(String updatedTime) {
            this.updatedTime = updatedTime;
            return this;
        }
        public String getUpdatedTime() {
            return this.updatedTime;
        }

    }

}
