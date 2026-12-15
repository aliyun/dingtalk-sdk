// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianDeviceResponseBody extends TeaModel {
    @NameInMap("result")
    public GetKanjianDeviceResponseBodyResult result;

    public static GetKanjianDeviceResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianDeviceResponseBody self = new GetKanjianDeviceResponseBody();
        return TeaModel.build(map, self);
    }

    public GetKanjianDeviceResponseBody setResult(GetKanjianDeviceResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetKanjianDeviceResponseBodyResult getResult() {
        return this.result;
    }

    public static class GetKanjianDeviceResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>80</p>
         */
        @NameInMap("batteryLevel")
        public Long batteryLevel;

        /**
         * <strong>example:</strong>
         * <p>BOUND</p>
         */
        @NameInMap("bindStatus")
        public String bindStatus;

        @NameInMap("chargeStatus")
        public Boolean chargeStatus;

        /**
         * <strong>example:</strong>
         * <p>OPEN</p>
         */
        @NameInMap("coverStatus")
        public String coverStatus;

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

        /**
         * <strong>example:</strong>
         * <p>1.0.0</p>
         */
        @NameInMap("firmwareVersion")
        public String firmwareVersion;

        /**
         * <strong>example:</strong>
         * <p>ONLINE</p>
         */
        @NameInMap("onlineStatus")
        public String onlineStatus;

        /**
         * <strong>example:</strong>
         * <p>1760000000000</p>
         */
        @NameInMap("recordingStartTimeMs")
        public Long recordingStartTimeMs;

        /**
         * <strong>example:</strong>
         * <p>0</p>
         */
        @NameInMap("signalStrength")
        public Long signalStrength;

        /**
         * <strong>example:</strong>
         * <p>32768</p>
         */
        @NameInMap("storageFreeMb")
        public Long storageFreeMb;

        /**
         * <strong>example:</strong>
         * <p>65536</p>
         */
        @NameInMap("storageTotalMb")
        public Long storageTotalMb;

        /**
         * <strong>example:</strong>
         * <p>IDLE</p>
         */
        @NameInMap("workStatus")
        public String workStatus;

        public static GetKanjianDeviceResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianDeviceResponseBodyResult self = new GetKanjianDeviceResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetKanjianDeviceResponseBodyResult setBatteryLevel(Long batteryLevel) {
            this.batteryLevel = batteryLevel;
            return this;
        }
        public Long getBatteryLevel() {
            return this.batteryLevel;
        }

        public GetKanjianDeviceResponseBodyResult setBindStatus(String bindStatus) {
            this.bindStatus = bindStatus;
            return this;
        }
        public String getBindStatus() {
            return this.bindStatus;
        }

        public GetKanjianDeviceResponseBodyResult setChargeStatus(Boolean chargeStatus) {
            this.chargeStatus = chargeStatus;
            return this;
        }
        public Boolean getChargeStatus() {
            return this.chargeStatus;
        }

        public GetKanjianDeviceResponseBodyResult setCoverStatus(String coverStatus) {
            this.coverStatus = coverStatus;
            return this;
        }
        public String getCoverStatus() {
            return this.coverStatus;
        }

        public GetKanjianDeviceResponseBodyResult setDeviceName(String deviceName) {
            this.deviceName = deviceName;
            return this;
        }
        public String getDeviceName() {
            return this.deviceName;
        }

        public GetKanjianDeviceResponseBodyResult setDeviceSn(String deviceSn) {
            this.deviceSn = deviceSn;
            return this;
        }
        public String getDeviceSn() {
            return this.deviceSn;
        }

        public GetKanjianDeviceResponseBodyResult setFirmwareVersion(String firmwareVersion) {
            this.firmwareVersion = firmwareVersion;
            return this;
        }
        public String getFirmwareVersion() {
            return this.firmwareVersion;
        }

        public GetKanjianDeviceResponseBodyResult setOnlineStatus(String onlineStatus) {
            this.onlineStatus = onlineStatus;
            return this;
        }
        public String getOnlineStatus() {
            return this.onlineStatus;
        }

        public GetKanjianDeviceResponseBodyResult setRecordingStartTimeMs(Long recordingStartTimeMs) {
            this.recordingStartTimeMs = recordingStartTimeMs;
            return this;
        }
        public Long getRecordingStartTimeMs() {
            return this.recordingStartTimeMs;
        }

        public GetKanjianDeviceResponseBodyResult setSignalStrength(Long signalStrength) {
            this.signalStrength = signalStrength;
            return this;
        }
        public Long getSignalStrength() {
            return this.signalStrength;
        }

        public GetKanjianDeviceResponseBodyResult setStorageFreeMb(Long storageFreeMb) {
            this.storageFreeMb = storageFreeMb;
            return this;
        }
        public Long getStorageFreeMb() {
            return this.storageFreeMb;
        }

        public GetKanjianDeviceResponseBodyResult setStorageTotalMb(Long storageTotalMb) {
            this.storageTotalMb = storageTotalMb;
            return this;
        }
        public Long getStorageTotalMb() {
            return this.storageTotalMb;
        }

        public GetKanjianDeviceResponseBodyResult setWorkStatus(String workStatus) {
            this.workStatus = workStatus;
            return this;
        }
        public String getWorkStatus() {
            return this.workStatus;
        }

    }

}
