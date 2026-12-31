// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListDigitalAvatarBindingsResponseBody extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>true</p>
     */
    @NameInMap("hasMore")
    public Boolean hasMore;

    @NameInMap("items")
    public java.util.List<ListDigitalAvatarBindingsResponseBodyItems> items;

    /**
     * <strong>example:</strong>
     * <p>84</p>
     */
    @NameInMap("nextCursor")
    public Long nextCursor;

    public static ListDigitalAvatarBindingsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListDigitalAvatarBindingsResponseBody self = new ListDigitalAvatarBindingsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListDigitalAvatarBindingsResponseBody setHasMore(Boolean hasMore) {
        this.hasMore = hasMore;
        return this;
    }
    public Boolean getHasMore() {
        return this.hasMore;
    }

    public ListDigitalAvatarBindingsResponseBody setItems(java.util.List<ListDigitalAvatarBindingsResponseBodyItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<ListDigitalAvatarBindingsResponseBodyItems> getItems() {
        return this.items;
    }

    public ListDigitalAvatarBindingsResponseBody setNextCursor(Long nextCursor) {
        this.nextCursor = nextCursor;
        return this;
    }
    public Long getNextCursor() {
        return this.nextCursor;
    }

    public static class ListDigitalAvatarBindingsResponseBodyItems extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>agent_example</p>
         */
        @NameInMap("agentId")
        public String agentId;

        /**
         * <strong>example:</strong>
         * <p>staff_example</p>
         */
        @NameInMap("userId")
        public String userId;

        public static ListDigitalAvatarBindingsResponseBodyItems build(java.util.Map<String, ?> map) throws Exception {
            ListDigitalAvatarBindingsResponseBodyItems self = new ListDigitalAvatarBindingsResponseBodyItems();
            return TeaModel.build(map, self);
        }

        public ListDigitalAvatarBindingsResponseBodyItems setAgentId(String agentId) {
            this.agentId = agentId;
            return this;
        }
        public String getAgentId() {
            return this.agentId;
        }

        public ListDigitalAvatarBindingsResponseBodyItems setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

}
