// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAtwoDeviceLocationResponseBody extends TeaModel {
    @NameInMap("formattedAddress")
    public String formattedAddress;

    @NameInMap("latitude")
    public String latitude;

    @NameInMap("longitude")
    public String longitude;

    public static QueryDingTalkAtwoDeviceLocationResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAtwoDeviceLocationResponseBody self = new QueryDingTalkAtwoDeviceLocationResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAtwoDeviceLocationResponseBody setFormattedAddress(String formattedAddress) {
        this.formattedAddress = formattedAddress;
        return this;
    }
    public String getFormattedAddress() {
        return this.formattedAddress;
    }

    public QueryDingTalkAtwoDeviceLocationResponseBody setLatitude(String latitude) {
        this.latitude = latitude;
        return this;
    }
    public String getLatitude() {
        return this.latitude;
    }

    public QueryDingTalkAtwoDeviceLocationResponseBody setLongitude(String longitude) {
        this.longitude = longitude;
        return this;
    }
    public String getLongitude() {
        return this.longitude;
    }

}
