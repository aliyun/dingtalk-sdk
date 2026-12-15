// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianDevicesResponseBody extends TeaModel {
    @NameInMap("result")
    public ListKanjianDevicesResponseBodyResult result;

    public static ListKanjianDevicesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianDevicesResponseBody self = new ListKanjianDevicesResponseBody();
        return TeaModel.build(map, self);
    }

    public ListKanjianDevicesResponseBody setResult(ListKanjianDevicesResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListKanjianDevicesResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListKanjianDevicesResponseBodyResultItems extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>manager1234</p>
         */
        @NameInMap("bindUserId")
        public String bindUserId;

        /**
         * <strong>example:</strong>
         * <p>store-front</p>
         */
        @NameInMap("deviceName")
        public String deviceName;

        /**
         * <strong>example:</strong>
         * <p>BV0000000001</p>
         */
        @NameInMap("deviceSn")
        public String deviceSn;

        public static ListKanjianDevicesResponseBodyResultItems build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianDevicesResponseBodyResultItems self = new ListKanjianDevicesResponseBodyResultItems();
            return TeaModel.build(map, self);
        }

        public ListKanjianDevicesResponseBodyResultItems setBindUserId(String bindUserId) {
            this.bindUserId = bindUserId;
            return this;
        }
        public String getBindUserId() {
            return this.bindUserId;
        }

        public ListKanjianDevicesResponseBodyResultItems setDeviceName(String deviceName) {
            this.deviceName = deviceName;
            return this;
        }
        public String getDeviceName() {
            return this.deviceName;
        }

        public ListKanjianDevicesResponseBodyResultItems setDeviceSn(String deviceSn) {
            this.deviceSn = deviceSn;
            return this;
        }
        public String getDeviceSn() {
            return this.deviceSn;
        }

    }

    public static class ListKanjianDevicesResponseBodyResult extends TeaModel {
        @NameInMap("hasMore")
        public Boolean hasMore;

        @NameInMap("items")
        public java.util.List<ListKanjianDevicesResponseBodyResultItems> items;

        /**
         * <strong>example:</strong>
         * <p>MTA</p>
         */
        @NameInMap("nextCursor")
        public String nextCursor;

        public static ListKanjianDevicesResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianDevicesResponseBodyResult self = new ListKanjianDevicesResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListKanjianDevicesResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public ListKanjianDevicesResponseBodyResult setItems(java.util.List<ListKanjianDevicesResponseBodyResultItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<ListKanjianDevicesResponseBodyResultItems> getItems() {
            return this.items;
        }

        public ListKanjianDevicesResponseBodyResult setNextCursor(String nextCursor) {
            this.nextCursor = nextCursor;
            return this;
        }
        public String getNextCursor() {
            return this.nextCursor;
        }

    }

}
