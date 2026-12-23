// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListA1IndustryUserDevicesResponseBody extends TeaModel {
    @NameInMap("result")
    public ListA1IndustryUserDevicesResponseBodyResult result;

    public static ListA1IndustryUserDevicesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListA1IndustryUserDevicesResponseBody self = new ListA1IndustryUserDevicesResponseBody();
        return TeaModel.build(map, self);
    }

    public ListA1IndustryUserDevicesResponseBody setResult(ListA1IndustryUserDevicesResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListA1IndustryUserDevicesResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListA1IndustryUserDevicesResponseBodyResultItems extends TeaModel {
        @NameInMap("deviceModel")
        public String deviceModel;

        @NameInMap("sn")
        public String sn;

        public static ListA1IndustryUserDevicesResponseBodyResultItems build(java.util.Map<String, ?> map) throws Exception {
            ListA1IndustryUserDevicesResponseBodyResultItems self = new ListA1IndustryUserDevicesResponseBodyResultItems();
            return TeaModel.build(map, self);
        }

        public ListA1IndustryUserDevicesResponseBodyResultItems setDeviceModel(String deviceModel) {
            this.deviceModel = deviceModel;
            return this;
        }
        public String getDeviceModel() {
            return this.deviceModel;
        }

        public ListA1IndustryUserDevicesResponseBodyResultItems setSn(String sn) {
            this.sn = sn;
            return this;
        }
        public String getSn() {
            return this.sn;
        }

    }

    public static class ListA1IndustryUserDevicesResponseBodyResult extends TeaModel {
        @NameInMap("items")
        public java.util.List<ListA1IndustryUserDevicesResponseBodyResultItems> items;

        @NameInMap("nextToken")
        public String nextToken;

        public static ListA1IndustryUserDevicesResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListA1IndustryUserDevicesResponseBodyResult self = new ListA1IndustryUserDevicesResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListA1IndustryUserDevicesResponseBodyResult setItems(java.util.List<ListA1IndustryUserDevicesResponseBodyResultItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<ListA1IndustryUserDevicesResponseBodyResultItems> getItems() {
            return this.items;
        }

        public ListA1IndustryUserDevicesResponseBodyResult setNextToken(String nextToken) {
            this.nextToken = nextToken;
            return this;
        }
        public String getNextToken() {
            return this.nextToken;
        }

    }

}
